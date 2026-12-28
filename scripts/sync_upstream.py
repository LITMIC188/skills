#!/usr/bin/env python3
"""Mirror-sync upstream skill repositories into categorized directories."""

import argparse
import filecmp
import json
import pathlib
import re
import shutil
import subprocess
import tempfile


def apply_rename_skill(skill_dir: pathlib.Path, rename_to: str) -> None:
    if not rename_to:
        return
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.exists():
        return
    text = skill_md.read_text(encoding="utf-8")
    updated = re.sub(r"(?m)^name:\s*\S+\s*$", f"name: {rename_to}", text, count=1)
    if updated != text:
        skill_md.write_text(updated, encoding="utf-8")


def dir_differs(src: pathlib.Path, dst: pathlib.Path) -> bool:
    if not dst.exists():
        return True
    dc = filecmp.dircmp(src, dst, ignore=[".git", ".DS_Store"])
    if dc.left_only or dc.right_only or dc.diff_files or dc.funny_files:
        return True
    for sub in dc.subdirs.values():
        if dir_differs_cmp(sub):
            return True
    return False


def dir_differs_cmp(dc: filecmp.dircmp) -> bool:
    if dc.left_only or dc.right_only or dc.diff_files or dc.funny_files:
        return True
    return any(dir_differs_cmp(sub) for sub in dc.subdirs.values())


def sync_dir(src: pathlib.Path, dst: pathlib.Path, dry_run: bool) -> bool:
    if not dir_differs(src, dst):
        return False
    if dry_run:
        return True
    if dst.exists():
        shutil.rmtree(dst)
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(src, dst, ignore=shutil.ignore_patterns(".git", ".DS_Store"))
    return True


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true", help="Check updates without writing files")
    parser.add_argument("--summary-file", default="", help="Optional path to write Markdown PR summary")
    args = parser.parse_args()

    repo_root = pathlib.Path(__file__).resolve().parent.parent
    cfg = json.loads((repo_root / "upstream.json").read_text(encoding="utf-8"))
    protected = set(cfg.get("protected", []))

    changed_items: list[str] = []
    errors: list[str] = []

    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = pathlib.Path(tmp)
        for source in cfg["sources"]:
            repo = source["repo"]
            branch = source.get("branch", "main")
            clone_dir = tmp_path / repo.replace("/", "__")
            url = f"https://github.com/{repo}.git"
            res = subprocess.run(
                ["git", "clone", "--depth", "1", "--branch", branch, url, str(clone_dir)],
                capture_output=True,
                text=True,
            )
            if res.returncode != 0:
                errors.append(f"- `{repo}` (`{branch}`): clone failed: {res.stderr.strip()}")
                continue

            rev = subprocess.run(
                ["git", "-C", str(clone_dir), "rev-parse", "--short", "HEAD"],
                capture_output=True,
                text=True,
            ).stdout.strip()

            for m in source["mappings"]:
                src_pattern = m["src"]
                dest_tpl = m["dest"]
                if src_pattern.endswith("/*"):
                    base = clone_dir / src_pattern[:-2]
                    if not base.exists():
                        continue
                    for item in sorted(base.iterdir()):
                        if not item.is_dir() or not (item / "SKILL.md").exists():
                            continue
                        rel_dest = dest_tpl.replace("{name}", item.name)
                        if rel_dest in protected:
                            continue
                        if sync_dir(item, repo_root / rel_dest, args.dry_run):
                            changed_items.append(f"- `{rel_dest}` ← `{repo}@{rev}` (`{item.name}`)")
                else:
                    item = clone_dir / src_pattern
                    if not item.exists():
                        continue
                    rel_dest = dest_tpl.replace("{name}", item.name)
                    if rel_dest in protected:
                        continue
                    apply_rename_skill(item, m.get("rename_skill", ""))
                    if sync_dir(item, repo_root / rel_dest, args.dry_run):
                        changed_items.append(f"- `{rel_dest}` ← `{repo}@{rev}`")

    lines = ["### 上游 Skills 镜像巡检报告", ""]
    if changed_items:
        lines.append(f"共检测到 **{len(changed_items)}** 个 Skill 有更新：")
        lines.extend(changed_items)
    else:
        lines.append("所有已映射的上游 Skill 均为最新版本，无变更。")
    if errors:
        lines.extend(["", "### 同步警告", *errors])

    report = "\n".join(lines) + "\n"
    print(report)
    if args.summary_file:
        pathlib.Path(args.summary_file).write_text(report, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
