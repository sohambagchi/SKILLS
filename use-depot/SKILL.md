---
name: use-depot
description: >
  Ships the user's Android apps through depot (~/dev/depot), the homelab update
  server and client library: wiring an app's flake and Gradle build to the
  client, meeting depot's rules for app ids, signing, versions and the "Check for
  updates" item, publishing builds with depot-publish, and testing updates on an
  emulator. Use when creating an Android app, adding self-updates to one,
  publishing or releasing a build, or debugging why an app doesn't update.
  Triggers: /use-depot, "depot", "publish the app", "release a build",
  "self-update", "check for updates", "depot-publish".
---

# use-depot

depot's repo is `~/dev/depot`. Its `README.md` ("App side", "Publishing") has the exact snippets to copy; `PROTOCOL.md` has the wire format, enrolment and verification rules. Read them before changing an app; don't re-derive the snippets.

## Wiring an app

Every one of these is required, and `depot-publish` or depot refuses a build that misses the checked ones.

1. **Flake:** input `depot.url = "git+file:///home/soham/dev/depot"` (following the app's nixpkgs), `depot.packages.${system}.depot-publish` in the dev shell, and `// depot.lib.depotEnv` merged into the `mkShell` attrs. Update with `nix flake update depot`.
2. **settings.gradle.kts:** include `:depot` only when `DEPOT_CLIENT` is set, mirrored into `build/depot-client` (README snippet). A build without it has no updater.
3. **app/build.gradle.kts:** `implementation(project(":depot"))` guarded by `findProject(":depot") != null`; `versionCode` = `git rev-list --count HEAD`, `versionName` = X.Y.Z from the latest `[X.Y.Z]` commit subject (see the **version-commit** skill).
4. **Application ids:** release `com.sohambagchi.<app>` (lowercase letters, digits, underscores), debug `applicationIdSuffix = ".debug"` with its own label via `manifestPlaceholders["appLabel"]`. The two are separate apps: they install side by side, and each updates only from builds published under its own id. depot treats a debuggable APK as debug and refuses an id whose `.debug` suffix doesn't match. Checked.
5. **Signing:** one key for every build, kept outside the repo (e.g. `~/.android/<app>.jks`); release and debug may share it. The first release pins the signer; a different key is refused for good.
6. **"Check for updates" item:** somewhere unobtrusive (settings, overflow or drawer menu) that calls `startActivity(Depot.updatesIntent(context))`. Checked in the APK's dex.
7. **Notifications:** the app requests `POST_NOTIFICATIONS` on Android 13+, or the "update ready" notification never shows.
8. **Platform:** `minSdk` 31 or later. The library refuses plain HTTP; hosts the app itself needs over HTTP go in `DEPOT_CLEARTEXT_HOSTS`. An app with its own `networkSecurityConfig` uses `tools:replace` and permits them itself.

## Publishing

From a clean, committed tree (commit first, per **version-commit**), so the version code is the commit count:

```sh
gradle assembleRelease assembleDebug
depot-publish app/build/outputs/apk/release/app-release.apk [--notes TEXT]   # notes default to the last subject
depot-publish app/build/outputs/apk/debug/app-debug.apk
```

- Never pass `--allow-dirty` without the user's say-so.
- A 409 means the version code isn't new or the signer differs: commit, rebuild, or fix the signing config. Never change a published app's key.

## Testing on an emulator

Boot one with the **android-emu** skill (depot's port is 5562). An emulator on malt can't reach depot's HTTPS name, so build its APK with `DEPOT_URLS=https://depot.wheat.sohambagchi.com,http://100.97.41.27:8473`. Then: open the app once to enroll, publish a newer build of the same build type as the installed one (a debug install never sees a release build), open "Check for updates", tap Install. The first install tap opens "Install unknown apps"; allow it and tap again.

## Not your call

Server changes (`~/dev/depot/server`), the malt systemd units, the Caddy proxy on buckwheat and `devices.json` are the user's infrastructure. Read the README's "Server (malt)" section to diagnose, and ask before changing or restarting any of it.
