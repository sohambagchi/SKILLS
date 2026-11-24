---
name: kustom
description: Documents Kustom (KWGT/KLWP 3.82) presets like an API spec — the ##KUSTOMCLIP## clip format, every module type and property, bindings and globals, the $…$ formula language, touch actions, animations, Flows and Pro limits — plus an emulator loop that pastes clips into real KWGT/KLWP and screenshots, round-trips and records them. Use when designing, writing, debugging or reviewing Kustom widgets, wallpapers, Komponents, clips or formulas. Triggers: "kustom", "KWGT", "KLWP", "komponent", "##KUSTOMCLIP##", "kustom formula", "widget clip".
---

# Kustom

Hand-write Kustom widgets as JSON clips that paste into the KWGT/KLWP editor, and check them in
real KWGT on an emulator. Everything here was derived from KWGT 3.82 (decompiled app, its bundled
presets, the official docs) and partly verified on-device; provenance tags say which
(`[code]`, `[preset]`, `[docs]`, `[verified]`, `[unverified]`; see [CONVENTIONS.md](CONVENTIONS.md)).

## How to use this skill

1. Read **0. Rules that bite** below before writing anything.
2. Open only the sections the task needs, via the index. Each file starts with a one-line summary
   and a numbered `Contents` list; headings carry their numbers (`2.4.3`), so cite them.
3. Write the clip, then run it through the emulator loop ([6.1](6-workflow/6.1-emulator-loop.md)):
   paste + screenshot to see it, `kclip --copy` to see what KWGT kept.
4. When you learn something new on-device, fix the relevant file and tag it `[verified]`.

## 0. Rules that bite

- **Wrapper:** `##KUSTOMCLIP##` / JSON `{"clip_version":1,"clip_cut":[],"clip_modules":[…]}` /
  `##KUSTOMCLIP##`. Prose before or after the markers **breaks the paste** ("JSON document was not
  fully consumed"); `// …` or `# …` comment lines are fine [1.1](1-format/1.1-clip.md) [verified].
- **Don't hand-write `internal_id`.** A supplied id is kept as is, so pasting the clip twice
  creates duplicate ids that confuse the editor [1.1](1-format/1.1-clip.md) [verified].
- **Paste needs the clipboard *label*** `KUSTOM_MODULES` (KWGT's own Copy sets it; `emu-clip`
  sets it on the emulator). Clips paste into the layer that is open in the editor [verified].
- **Unknown or inapplicable keys are silently dropped**, defaults are omitted; an unknown enum
  value becomes that enum's first value; colours must be `#RRGGBB`/`#AARRGGBB` (`#F00`/`red` →
  white); an unknown icon name draws a "!" circle [2.0](2-modules/2.0-overview.md), [2.13](2-modules/2.13-enums.md) [verified].
- **Set sizes explicitly.** `text_size`, `shape_width`, `shape_height` default to 20 (small) and
  `text_align` to `LEFT` [2.4](2-modules/2.4-text.md), [2.6](2-modules/2.6-shape.md).
- **No `SINGLE_FIXED_WIDTH` text inside Komponents** — it can blank the whole Komponent
  [2.4.2](2-modules/2.4-text.md) [verified]. Any property can be a formula (padding, width, colour),
  which is how to lay out grids and per-index rows inside a Komponent.
- **Positioning:** `position_offset_x/y` only act on direct children of the root; inside
  Stack/Overlap/Komponent use padding. Positive offsets always move inward from the anchored edge
  [2.1](2-modules/2.1-common.md) [verified]. A shadow enlarges a module's box and shifts anchored
  shapes away from the shadow side [2.12](2-modules/2.12-paint-fx.md).
- **Sizes are in units** (≈1.69 px each on the default 4x2 emulator widget, ~474×396 units)
  [2.0](2-modules/2.0-overview.md). Out-of-range values are kept, not clamped.
- **`config_tz`:** an IANA id (`"Asia/Kolkata"`) or a **number of minutes** (`"330"`); `"+5"`,
  `"GMT+5"` fall back to the parent zone [2.1](2-modules/2.1-common.md) [verified].
- **Shape geometry surprises:** `TRIANGLE` points right; `EXAGON` is pointy-topped; SLICE/progress
  rings start at 12 o'clock clockwise; `SWEEP` gradients start at 6 o'clock [2.6](2-modules/2.6-shape.md).
- **Property modes are a bitmask** in `internal_toggles`: 10 = formula (`internal_formulas`),
  100 = global (`internal_globals`), +1 = locked; a missing global silently falls back to the static
  value. Write toggles as plain integers: `10`/`10.0`/`"10"` work on modules but `"10.0"` silently
  kills the whole paste, and a global's own `toggles: 100.0` is ignored [3.1](3-bindings/3.1-property-modes.md), [3.2](3-bindings/3.2-globals.md) [verified].
- **`config_visible` exists only on layers** (Overlap/Stack/Komponent); to show/hide a shape or
  text, wrap it in an Overlap [3.1](3-bindings/3.1-property-modes.md) [verified].
- **Global scope:** modules inside a Komponent see only that Komponent's globals (`gv(root_id)` is
  empty); `kwgt://global/<id>/<v>` links and broadcasts reach root globals only [3.3](3-bindings/3.3-komponents.md), [5.4](5-interaction/5.4-integrations.md) [verified].
- **Formulas:** a comma always splits arguments, so quote patterns with commas
  (`$df("EEEE, MMM d")$`); `+` turns numeric text into numbers (leading zeros vanish); `if`
  evaluates every branch; there is no `tasker()` (use `br(tasker, VAR)`); nothing reads Google
  Tasks [4.0](4-formulas/4.0-syntax.md), [4.12](4-formulas/4.12-integrations.md).
- **Formula results seen on-device** [verified]: `$tf(a2h)$` → `2 hours from now`;
  `ci(title, 0)` returns today's all-day event first — use `e0` for "next/current meeting";
  week starts Sunday on en-US (`df(e)`/`df(f)`); date arithmetic can lose seconds (add `+ 0` to
  function results used as dates); `dp()` patterns must be quoted; Material You `si(sysca1, 0)` is
  black and `100` white [4.2](4-formulas/4.2-datetime.md), [4.10](4-formulas/4.10-calendar.md), [4.7](4-formulas/4.7-battery-system.md).
- **Data sources:** weather works in the free build with the default OpenWeatherMap provider (no
  key); calendar needs READ_CALENDAR; media needs notification access [4.6](4-formulas/4.6-weather-astro-location.md), [4.1](4-formulas/4.1-index.md).
- **Touch:** action names are upper case (`OPEN_LINK`; lower case becomes no action); phone links
  need `tel://123` (`tel:123` opens a broken browser URL); a tap on a child fires only the child's
  event; a tap where no event is defined opens the editor [5.1](5-interaction/5.1-touch.md) [verified].
- **KWGT specifics:** only `SINGLE_TAP` touches fire; animations never run; `MovieModule` is
  dropped; Remote Editor, preset import and loading local presets are Pro — clip paste is free
  [5.1](5-interaction/5.1-touch.md), [5.2](5-interaction/5.2-animations.md), [6.2](6-workflow/6.2-pro-and-limits.md).
- **KLWP differences** (rows tagged **KLWP only** / **KWGT only**): same engine and clip format, but
  the wallpaper is one screen that does not scroll by itself. Page-linked motion needs a `SCROLL`
  animation, and `si(screen)` snaps at half a swipe. Animations run only on **root children**; on nested
  modules the key is dropped. Root children: 92 max, default anchor `TOP` (top centre), no root touch. The editor
  opens directly. `ACCELERATE`/`DECELERATE` eases are broken (huge or mirrored scales; avoid `ANTICIPATE*` too) and
  `mode` does nothing. `UP_TO_CENTER` animates only on pages before the rest page, `FROM_CENTER` only after it.
  On the wallpaper, Text and layer roots can stay blank after a reload and Text shows values one update late,
  so test with plain shapes. Mostly verified in KLWP: [7.0](7-klwp/7.0-overview.md), [7.2](7-klwp/7.2-animations.md),
  [6.3](6-workflow/6.3-klwp-and-animations.md).

## Index

### 1 Format — what goes on the clipboard and in preset files
- [1.1 Clip](1-format/1.1-clip.md): wrapper, the 5 clip types and their labels, `clip_cut`, what paste does with ids/globals/komponents.
- [1.2 Preset files](1-format/1.2-preset-files.md): `.kwgt`/`.klwp`/`.komp` zip layout, `preset_info`, `preset_root`.
- [1.3 Values](1-format/1.3-values.md): numbers, booleans, enums, colours, `kfile://`/`iconify://` URIs, escaping, ids.

### 2 Modules — the tree and every property
- [2.0 Overview](2-modules/2.0-overview.md): the 12 `internal_type`s, nesting, z-order, `internal_*` keys, parsing fallbacks, units/scale.
- [2.1 Common](2-modules/2.1-common.md): anchor/offset/padding, `config_*` (visibility, stacking, scale, tz, location), rotation.
- [2.2 Root](2-modules/2.2-root.md): root layer, background, root-only keys.
- [2.3 Layers](2-modules/2.3-layers.md): Overlap, Stack, Komponent containers; layer alpha/filter/shader fx.
- [2.4 Text](2-modules/2.4-text.md) · [2.5 Curved text](2-modules/2.5-curved-text.md) · [2.6 Shape](2-modules/2.6-shape.md) · [2.7 Font icon](2-modules/2.7-font-icon.md)
- [2.8 Progress](2-modules/2.8-progress.md) · [2.9 Series](2-modules/2.9-series.md) · [2.10 Image](2-modules/2.10-image.md) · [2.11 Movie](2-modules/2.11-movie.md) (**KLWP only**)
- [2.12 Paint & fx](2-modules/2.12-paint-fx.md): colour, stroke, gradients/textures, masks, glass, shadows.
- [2.13 Enums](2-modules/2.13-enums.md): all 38 enums with serialized values; enum → key index.

### 3 Bindings — static, formula or global
- [3.1 Property modes](3-bindings/3.1-property-modes.md): toggle bitmask, resolution order, coercion.
- [3.2 Globals](3-bindings/3.2-globals.md): `globals_list` schema, the 10 global types, global→global binding, scoping, `gv()`.
- [3.3 Komponents](3-bindings/3.3-komponents.md): exposed globals, overrides, locking, a template.

### 4 Formulas — the `$…$` language
- [4.0 Syntax](4-formulas/4.0-syntax.md): tokenizer, operators/precedence, coercion, `if`, `lv`, date strings, BBCode, gotchas.
- [4.1 Index](4-formulas/4.1-index.md): all 33 functions with arity; permissions/setup table.
- [4.2 Date & time](4-formulas/4.2-datetime.md) `df dp tf tu` · [4.3 Text](4-formulas/4.3-text.md) `tc` · [4.4 Logic, math, vars](4-formulas/4.4-logic-math-vars.md) `if mu fl lv gv gh`
- [4.5 Colour](4-formulas/4.5-color.md) `ce cm bp` · [4.6 Weather, astro, location](4-formulas/4.6-weather-astro-location.md) `wi wf ai aq li`
- [4.7 Battery & system](4-formulas/4.7-battery-system.md) `bi si` · [4.8 Network, resources, fitness](4-formulas/4.8-network-resources-fitness.md) `nc rm ts fd`
- [4.9 Media](4-formulas/4.9-media.md) `mi mq` · [4.10 Calendar](4-formulas/4.10-calendar.md) `ci` · [4.11 Notifications](4-formulas/4.11-notifications.md) `ni uc`
- [4.12 Integrations](4-formulas/4.12-integrations.md) `wg br sh`, Tasker, Google Tasks workarounds.

### 5 Interaction
- [5.1 Touch](5-interaction/5.1-touch.md): `internal_events` schema, touch types, all 12 actions and their params.
- [5.2 Animations](5-interaction/5.2-animations.md): schema and types (**KLWP only**; runtime in [7.2](7-klwp/7.2-animations.md)).
- [5.3 Flows](5-interaction/5.3-flows.md): strict flow schema, triggers, actions, data passing.
- [5.4 Integrations](5-interaction/5.4-integrations.md): `SEND_VAR` broadcasts, Tasker plugin, `kwgt://global/…` links, refresh broadcasts.

### 6 Workflow
- [6.1 Emulator loop](6-workflow/6.1-emulator-loop.md): `android-emu` + `emu-clip` + `kclip` (paste, reset, copy-back, screenshot).
- [6.2 Pro & limits](6-workflow/6.2-pro-and-limits.md): free vs Pro gates, the experimental-mode unlock, engine limits.
- [6.3 KLWP & animations](6-workflow/6.3-klwp-and-animations.md): KLWP setup, `kclip --app klwp`, `kanim` (record a trigger → contact sheet + motion metrics).

### 7 KLWP — the live-wallpaper differences
- [7.0 Overview](7-klwp/7.0-overview.md): what KLWP adds or changes vs KWGT, one table linked into the tagged rows.
- [7.1 Root, screens and scrolling](7-klwp/7.1-root-and-screens.md): canvas, launcher offsets, `si(screen…)`, visibility by screen, root keys, root-child limits, `xscreens`.
- [7.2 Animations](7-klwp/7.2-animations.md): how KLWP runs them: triggers, timing, scroll/time maths per action, easing, keyframes, testing.
- [7.3 Editor and files](7-klwp/7.3-editor-and-files.md): activity names, opening the editor, setting the wallpaper, clipboard, `.klwp`, links, Pro.

## Minimal example

```
##KUSTOMCLIP##
{"clip_version":1,"clip_cut":[],"clip_modules":[
 {"internal_type":"StackLayerModule","config_stacking":"VERTICAL_CENTER","viewgroup_items":[
  {"internal_type":"TextModule","text_expression":"$df(HH:mm)$","text_size":48.0,"paint_color":"#FFE8E8E6"},
  {"internal_type":"ShapeModule","shape_type":"RECT","shape_width":160.0,"shape_height":4.0,
   "shape_corners":2.0,"paint_color":"#FFE8B86B"}]}]}
##KUSTOMCLIP##
```
