# Docs, comments and commits name things instead of labelling them

- docky has a no-labels rule covering reports, code comments, commit messages and artifacts, and a rule for short, balanced code comments.
- docky numbers each TODO list and board column with dotted nesting (`1`, `1.1`, `1.2.4`). Plans are identified by timestamp, and a plan put into action becomes numbered TODO items or cards. Changelogs leave next steps to the TODO list.
- version-commit puts the code, changelog, ADR and TODO update in one commit, and its body says only what the commit did.
- arty requires descriptive slugs for row ids, option keys and claim ids, and never shows them. The console and `arty sync` read card numbers as positions and show them next to the card, so a renumbered card keeps its age.
- arty's skill and sync output refer to sections by name instead of number.
- The console no longer numbers proposals ("Decision · № 01") or map and report rows.
- Rationale: see ADR [names, not labels](../adr/2026-11-07-0134-names-not-labels.md)
