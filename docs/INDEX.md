# Index

- [Console](https://claude.ai/artifact/3w8HNz6wdanyNr3NAmiUMt) — this project's dashboard

## Decisions

- [2026-10-20-1111-decisions-live-in-git](adr/2026-10-20-1111-decisions-live-in-git.md) — git keeps the facts, the console projects them
- [2026-10-20-1114-every-project-keeps-a-docs-tree](adr/2026-10-20-1114-every-project-keeps-a-docs-tree.md) — `docs/` is allowed here, and required wherever there is a console
- [2026-10-20-1112-map-staleness-is-a-commit-range](adr/2026-10-20-1112-map-staleness-is-a-commit-range.md) — a map goes stale by commit range, which names the commits
- [2026-10-21-2323-the-stale-clock-runs-from-git](adr/2026-10-21-2323-the-stale-clock-runs-from-git.md) — staleness is derived, and the 30-day clock counts from the history
- [2026-11-07-0134-names-not-labels](adr/2026-11-07-0134-names-not-labels.md) — no coined labels; TODO numbers are positions, never cited

## Changes

- [2026-11-30-2210-tasteful-readme-skill](changelog/2026-11-30-2210-tasteful-readme-skill.md) — a skill for README front pages, built on blot's
- [2026-11-30-2118-android-emu-and-use-depot-skills](changelog/2026-11-30-2118-android-emu-and-use-depot-skills.md) — skills for the Android emulator flake and for shipping apps through depot
- [2026-11-07-0134-names-not-labels](changelog/2026-11-07-0134-names-not-labels.md) — docs, comments and commits name things; TODO lists are numbered by position
- [2026-10-20-1116-docs-tree-and-stale-deadline](changelog/2026-10-20-1116-docs-tree-and-stale-deadline.md) — the repository keeps its own decisions; stale maps get 30 days
