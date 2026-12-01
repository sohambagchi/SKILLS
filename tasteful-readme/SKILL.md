---
name: tasteful-readme
description: >
  Writes or revises a project's root README.md as a front page: a light/dark
  banner, a few badges, a one-paragraph pitch, a hero image, verified features,
  reproducible screenshots with captions, try-it steps, development commands
  grouped by task, and licence credits. It keeps the page honest, compact and
  free of repetition. Use when creating a README, giving a project a front page,
  refreshing a README after features ship, or reviewing one. Triggers:
  /tasteful-readme, "write a README", "make the README nice", "front page",
  "add screenshots to the README", "the README is out of date".
---

# tasteful-readme

The README is a front page for two readers. The first wants to know what the project is and whether it is for them. The second wants to build it. Serve the first reader in the opening screen and the second below it. Every claim has to be true of the code at HEAD.

Work in place on the current branch: no worktree or extra branch. Stage only `README.md`, `assets/readme/` and the docs record, so other uncommitted work stays out of the commit.

## Order

Keep this order and leave out any section that would be empty:

1. Banner, badges
2. Pitch: one paragraph
3. Hero image
4. **Features**, ending with one "Still to come" line
5. **Screenshots** (or **Demo**)
6. **Install** or **Try it**: for users, without a build
7. **Develop**: commands grouped by task
8. **How it's built**: a module map, only when there is more than one module, ending with the docs pointer
9. **Docs**: one pointer to `docs/INDEX.md`, only when there is no module map
10. **Licence**, with third-party credits

Section headings are short and plain, at most three words. Don't add a table of contents, because the forge generates one. Use the project's spelling (colour/color, licence/license) throughout, headings included.

## Banner and badges

- Put the README's own images in `assets/readme/`. Keep the total under about 500 KB, and keep each PNG under about 60 KB (use `oxipng`/`pngquant`, or WebP).
- The banner is an SVG with `viewBox`, a `<title>`, the project's logo, its name, a tagline of five words or fewer, and one motif drawn from the product itself. Use the app's own palette.
- An SVG shown through `<img>` can't load web fonts. Convert the text to outlines, or use a system stack such as `system-ui, -apple-system, 'Segoe UI', Helvetica, Arial, sans-serif`. Don't name a bundled font and hope it is installed.
- Make the light and dark versions of the banner, and of every image with a background, switch through `<picture>`:

  ```html
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/readme/x-dark.png">
    <img alt="<what the image shows>" src="assets/readme/x-light.png" width="100%">
  </picture>
  ```
  If an image has no dark version, it has to look right on a dark page too, so give it its own opaque background. Either all screenshots in the grid get dark versions or none do.
- Badges state facts that a reader would otherwise have to look up: licence, minimum platform, latest release, CI status. Use at most four. Leave out tech-stack badges unless the stack is the selling point. Use `img.shields.io` with colours from the palette, and no logos except the platform's own.

## Pitch

Write a single paragraph of two to four sentences that says what the project is, who or what device it is for, and the one property that sets it apart. Write it in plain present tense. Don't use adjectives like "blazing", "beautiful" or "simple", and don't use emoji. Name real hardware and versions when the project targets them.

## Features

- Use one bullet per area. Start each with a **bold noun.** and follow it with one or two sentences. Name the concrete things and limits ("20% to 800%", "at most 1600 px", "PNG, PDF and SVG").
- Six to ten bullets is enough. A bullet that needs a third sentence or a parenthetical setup step should become its own short section after Features.
- List only features that have shipped. Check each one against the changelogs or the code. Don't list developer-only plumbing (updaters, debug screens) as a feature; that belongs in Develop.
- End with one line: `Still to come: <a few items>. Open work is in [docs/TODO.md](docs/TODO.md).` Don't link TODO anywhere else.

## Screenshots

- Generate screenshots, don't capture them by hand. Use test renders (Robolectric, Paparazzi, Playwright), a scripted emulator, or a headless browser, using sample data that is committed to the repo. Add a single line under the heading that says how the screenshots are made and how to regenerate them, including the command or test name.
- Lay them out as a two-column `<table>` with `<td width="50%" align="center">`. Put a caption under each image in `<br><sub>…</sub>`.
- Alt text says what the image shows. The caption says what to notice in it. They should not repeat each other.
- Show the core interaction moving when stills can't. For example, a pen app shows ink appearing and a CLI shows a run. Use a short loop (under 5 s and under 2 MB, as GIF or WebP, or an MP4 uploaded to the forge) placed as the hero image or at the top of Screenshots.
- Present a phone or narrow layout as a single centred image about 240 px wide, not a full table cell.

## Install and Develop

- Install comes before Develop. It tells a user how to get a build without a toolchain: a release link, a package command, or where the built artifact lands. A project with nothing to install leaves the section out.
- Develop puts commands in fenced `sh` blocks with one command per line and a trailing `#` comment. Align the comments in a column. Use one block per task, each under a short bold lead-in (**Set up**, **Test**, **Build and release**, **Server**). Don't write one block of twenty lines.
- Write every command so that it runs from the repo root as written. Explain environment variables and ports at the point where they are used.
- Leave the user's private infrastructure (host names, LAN ports, personal tool paths) out of the public commands. When a command needs it, show a placeholder and explain it in one line.
- Don't put secrets in the README, not even weak ones such as a keystore password. Point to the untracked file that holds them.
- One-time setup (a signing key, a token) goes in a short paragraph after the blocks, with the command in its own fenced block rather than inline.

## How it's built, Docs, Licence

- **How it's built:** a list or table of one line per top-level module or directory saying what it owns. Leave out file trees. End with the one sentence linking `docs/INDEX.md`.
- **Docs:** when there is no module map, one sentence linking `docs/INDEX.md`. Don't summarize the docs in the README.
- **Licence:** the licence name and a link to `LICENSE`, then one sentence naming each bundled third-party font, library or port with its licence. Say where the full texts ship (for example an About screen).

## Say each thing once

A fact appears in one section. Other sections link to it with an anchor (`[Develop](#develop)`) and don't repeat it. In particular, the TODO link, the "how screenshots are made" note and the setup steps each appear exactly once. Facts already covered by `docs/` get a link, not a copy (`docky` owns that tree).

## Before finishing

- Check every relative link and image path against `git ls-files`.
- View the README rendered in both colour schemes. Use the forge after pushing, or a local GFM preview with the OS theme switched.
- Run `du -ch assets/readme/*` and check it against the size budget.
- Read the features against the latest changelogs one more time.
- When the project has a `docs/` tree, record the README change with `docky`.
