# Things are named, not labelled; TODO lists are numbered by position

**Status:** accepted

**Context:** Reports, comments, commits and artifacts kept coining identifiers for decisions, plans, options, claims and tasks (`C29`, `P2`, `A6`). They say nothing about the thing, and with enough of them a reader can't tell which is which.
**Decision:** Nothing gets a coined label. An ADR or plan is named by its title or timestamped filename, a task by its text, an option or claim by its label; database ids are descriptive slugs that are never shown. TODO items are numbered per list with dotted nesting (`1`, `1.2`, `1.2.4`), and the number is a position: it changes when items move and is never cited. A plan turned into action becomes numbered TODO items or board cards. One commit carries the code, changelog, ADR and TODO update, and its body says only what the commit did.
**Alternatives:** Stable task ids (`T-14`) — they would survive moves, but they are exactly the kind of label this removes.
**Consequences:** arty strips the number off a card before matching it across versions of `TODO.md`, so renumbering doesn't reset its age. Section cross-references in arty's skill and output use section names.
