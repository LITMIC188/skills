# Local Markmap runtime

The two language skills ship identical renderer code and exact-version package manifests. Markdown generation needs no npm dependency. HTML rendering needs Node.js 18+ and `markmap-cli` 0.18.12 from the supplied lockfile.

Use a writable local runtime directory. Copy [package.json](../package.json) and [package-lock.json](../package-lock.json) there, then run:

```text
npm ci --ignore-scripts --no-audit --no-fund --prefix "<runtime-dir>"
node "<skill-dir>/scripts/render.mjs" "<input.md>" --runtime-dir "<runtime-dir>"
```

Prepare this runtime when the requested render needs it and host authorization permits the installation and network access. Avoid shared dependency directories and global installs. Reuse a compatible runtime across both language skills with `--runtime-dir`; each skill remains independently distributable. The renderer checks the exact installed version, invokes the CLI without a shell, embeds offline assets, and refuses to publish over an existing file. Return code 3 means missing/mismatched runtime; keep the Markdown and explain the limit.
