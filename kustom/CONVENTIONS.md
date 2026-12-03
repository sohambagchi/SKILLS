# Conventions for this skill's reference files

Every file under the numbered folders follows these rules so the skill reads like one API spec.

## File layout

- Path = section number + slug: `2-modules/2.3-text.md`. Sub-sections inside a file are numbered
  `2.3.1`, `2.3.2`, … and each heading carries its number: `## 2.3.1 Text properties`.
- Line 1: `# <number> <Title>`; line 2: a one-sentence summary; then a short `Contents` list of the
  file's numbered sub-sections. No other preamble.
- Keep each file focused; split rather than exceed ~400 lines.

## Property tables

```
| Key | Type | Default | Values / range | Notes |
|---|---|---|---|---|
| `text_size` | float (dp) | `20` | > 0 | Font size. |
```

- **Key** is the exact JSON key. **Default** is what the app assumes when the key is absent (keys at
  their default are not written by the app).
- **Type** vocabulary: `string`, `formula` (string evaluated as a Kustom formula when it contains
  `$…$`), `float`, `int`, `bool`, `color` (`#AARRGGBB`), `enum:<Name>` (list the values, or link
  the enum's section), `uri:font`, `uri:bitmap`, `object`, `array`. Add units in brackets (dp, °, %).
- Enums get their own table: `| Value | Meaning |`, values exactly as serialized.

## Provenance tags

End a row's Notes (or a paragraph) with one tag when the source matters:
- `[code]` read from the decompiled app (no class names or code quotes in the skill; describe
  behaviour instead).
- `[preset]` seen in the bundled presets/komponents or the user's reference clips.
- `[docs]` from docs.kustom.rocks.
- `[verified]` rendered/pasted in KWGT on the emulator and observed.
- `[unverified]` inferred; treat with care.

## App tags

The skill covers KWGT and KLWP. Everything applies to both unless tagged:
- **`KLWP only`** (bold, in a row's Notes, a bullet or a heading): works or exists only in KLWP. KWGT
  ignores, drops or hides it. It may also work in KLCK/KWCH, which this skill does not cover.
- **`KWGT only`**: the reverse, e.g. root touch events or the autosave backup.
- Put the tag where the difference is, and add a short clause with the KLWP behaviour and a link
  into [7-klwp](7-klwp/7.0-overview.md). Where KWGT behaviour is `[verified]` and KLWP differs, keep
  the verified text and add the KLWP behaviour next to it with its own tag (usually `[code]`).
- A row that only *restricts* something in KLWP ("not offered on KLWP root children") names KLWP in plain
  text, without the tag.
- `[verified]` without an app name means KWGT; write "verified in KLWP" once a KLWP check is done.

## Style

- Spec voice: precise, terse, no marketing. Examples are short JSON fragments or formulas.
- Never paste decompiled source. Describe what it does.
- Cross-link with relative links and section numbers: `see [3.1](3-bindings/3.1-property-modes.md)`.
