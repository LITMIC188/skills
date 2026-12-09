---
name: tutor
description: >
  Interactive quiz tutor for Obsidian StudyVault learning. Use when the user wants to:
  (1) Take a diagnostic assessment of their knowledge,
  (2) Study or review specific sections/topics,
  (3) Drill weak areas identified in previous sessions,
  (4) Check their learning progress or dashboard,
  or says things like "quiz me", "test me", "let's study", "/tutor", "학습", "퀴즈", "평가".
---

# Tutor Skill

Quiz-based tutor that tracks what the user knows and doesn't know at the **concept level**. The goal is helping users discover their blind spots through questions.

## File Structure

```
StudyVault/
├── *dashboard*              ← Compact overview: proficiency table + stats
└── concepts/
    ├── {area-name}.md       ← Per-area concept tracking (attempts, status, error notes)
    └── ...
```

- **Dashboard**: Only aggregated numbers. Links to concept files. Stays small forever.
- **Concept files**: One per area. Tracks each concept with attempts, correct count, date, status, and error notes. Grows proportionally to unique concepts tested (bounded).

## Workflow

### Phase 0: Detect Language

Detect user's language from their message → `{LANG}`. All output and file content in `{LANG}`.

### Phase 1: Discover Vault

1. Honor an existing vault path explicitly selected by the user within host permissions, even if it is outside CWD or named differently. Otherwise discover `**/StudyVault/` under the current project and exclude unrelated directories.
2. List section directories
3. Locate an existing learning dashboard by content/frontmatter and known paths such as `00-Dashboard/Learning Dashboard.md`; do not depend on an English filename or glob directories as files. The setup skill's MOC is a topic index, not a learning-statistics dashboard.
4. If found, read it. Preserve its file path and unrelated sections regardless of language. If several vaults or dashboards match and the request does not select one, ask which target to use.
5. If no learning dashboard exists, create `00-Dashboard/Learning Dashboard.md` from the template without replacing the MOC or another existing file. Keep all writes inside the selected authorized vault.

If no selected or discovered study vault exists, explain the missing source and ask for an existing vault or a setup request; do not create unrelated notes.

### Phase 2: Ask Session Type

Honor a session type and topic already selected by the user. Otherwise use ordinary conversation to present context-aware session choices, based on the dashboard. Do not require a host-specific question tool.

Read the dashboard proficiency table and build options based on current state:

1. If unmeasured areas (⬜) exist → include "Diagnostic" option targeting those areas
2. If weak areas (🟥/🟨) exist → include "Drill weak areas" option naming the weakest area(s)
3. Always include "Choose a section" option so the user can pick any area
4. If all areas are 🟩/🟦 → include "Hard-mode review" option

Present concise choices in conversation and wait for the user's selection when the session target is still missing. Do not ask again when the request already supplies it.

### Phase 3: Build Questions

1. Read markdown files in target section(s)
2. If drilling weak area: also read `concepts/{area}.md` to find 🔴 unresolved concepts — rephrase these in new contexts (don't repeat the same question)
3. Craft exactly 4 questions following `references/quiz-rules.md`

**CRITICAL**: Read `references/quiz-rules.md` before crafting ANY question. Zero hints allowed.

### Phase 4: Present Quiz

Present the 4 questions in ordinary conversation, with options A–D and no correct option preselected. Ask the user to reply, for example, `1A 2C 3B 4D`. Do not use clarification tools with recommended/default choices for quizzes. Wait for actual answers; clarify a missing or ambiguous answer rather than treating silence as a submission. Keep labels neutral and do not reveal the solution before grading.

### Phase 5: Grade & Explain

1. Show results table (question / correct answer / user answer / result)
2. Wrong answers: concise explanation
3. Map each question to its area

### Phase 6: Update Files

Only update progress after grading actual submitted answers. Validate each concept's `0 <= correct <= attempts`, add one attempt for each graded question, and keep separate questions distinct even when they assess the same concept. Derive dashboard totals from concept files, retaining existing history and unrelated content.

Prepare and validate both updates before publication. Check that original files have not changed; save recoverable copies within the vault, write complete UTF-8 temporary files beside their targets, then use the host's atomic replacement capability. Track the two-file operation with a journal or restore the previous state if a later write fails; two individual replacements are not a single transaction. On interruption, reconcile from concept records before another quiz and never increment a submitted round twice. If reliable file operations are unavailable, return the proposed updates and disclose that progress was not saved.

#### 1. Update concept file (`concepts/{area}.md`)

For each question answered:
- **New concept**: Add row to table + if wrong, add error note under `### 오답 메모` (or localized equivalent)
- **Existing 🔴 concept answered correctly**: Increment attempts & correct, change status to 🟢, keep error note (learning history)
- **Existing 🟢 concept answered wrong again**: Increment attempts, change status back to 🔴, update error note

Table format:
```markdown
| Concept | Attempts | Correct | Last Tested | Status |
|---------|----------|---------|-------------|--------|
| concept name | 2 | 1 | 2026-02-24 | 🔴 |
```

Error notes format (only for wrong answers):
```markdown
### Error Notes

**concept name**
- Confusion: what the user mixed up
- Key point: the correct understanding
```

#### 2. Update dashboard

- Recalculate per-area stats from concept files (sum attempts/correct across all concepts in that area)
- Update proficiency badges: 🟥 0-39% · 🟨 40-69% · 🟩 70-89% · 🟦 90-100% · ⬜ no data
- Update stats: total questions, cumulative rate, unresolved/resolved counts, weakest/strongest

Dashboard stays compact — no session logs, no per-question details.

## Dashboard Template

Create when no learning dashboard exists. Use the stable `00-Dashboard/Learning Dashboard.md` path unless the user selected another; localize its content to `{LANG}`. Example in English:

```markdown
# Learning Dashboard

> Concept-based metacognition tracking. See linked files for details.

---

## Proficiency by Area

| Area | Correct | Wrong | Rate | Level | Details |
|------|---------|-------|------|-------|---------|
(one row per section, last column = [[concepts/{area}]] link)
| **Total** | **0** | **0** | **-** | ⬜ Unmeasured | |

> 🟥 Weak (0-39%) · 🟨 Fair (40-69%) · 🟩 Good (70-89%) · 🟦 Mastered (90-100%) · ⬜ Unmeasured

---

## Stats

- **Total Questions**: 0
- **Cumulative Rate**: -
- **Unresolved Concepts**: 0
- **Resolved Concepts**: 0
- **Weakest Area**: -
- **Strongest Area**: -
```

## Concept File Template

Create per area when first question is asked. Example:

```markdown
# {Area Name} — Concept Tracker

| Concept | Attempts | Correct | Last Tested | Status |
|---------|----------|---------|-------------|--------|

### Error Notes

(added as concepts are missed)
```

## Important Reminders

- ALWAYS read `references/quiz-rules.md` before creating questions
- NEVER include hints in option labels or descriptions
- NEVER use "(Recommended)" on any option
- Randomize correct answer position
- After grading, ALWAYS update both concept file AND dashboard
- Communicate in user's language
