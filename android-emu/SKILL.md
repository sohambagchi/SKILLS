---
name: android-emu
description: >
  Runs a headless Android emulator and SDK from the android-emu flake
  (~/dev/android-emu): booting, stopping and screenshotting with the emu-*
  scripts, pulling the SDK into another project's dev shell, picking API levels,
  and sharing malt's emulators with other sessions. Use when building, installing
  or testing an Android app, booting an emulator, taking a device screenshot, or
  adding Android tooling to a flake. Triggers: /android-emu, "emulator",
  "android emulator", "emu-up", "boot the emulator", "screenshot the app", "adb".
---

# android-emu

The flake is `~/dev/android-emu`. Its `README.md` has the settings; `DEV_GUIDE.md` covers Gradle, logcat, networking, tests, other images, and kernel work. Read the relevant section before going beyond what is here.

## Run

```sh
nix develop ~/dev/android-emu   # adb, emulator, avdmanager, emu-* scripts; ANDROID_HOME set
emu-up [--window]               # create the AVD on first run, cold-boot, wait for boot
emu-shot [file.png]             # prints the screenshot's path; view it to see the screen
emu-down
```

Without the shell: `nix run ~/dev/android-emu#emu-up`.

- Settings: `EMU_API` (from the levels the SDK was built with; default the first), `EMU_NAME` (default `emu-$EMU_API`), `EMU_PORT` (even, 5554–5584; serial `emulator-$EMU_PORT`), `EMU_BOOT_TIMEOUT` (default 300 s).
- Logs and screenshots: `~/.local/state/android-emu/`. On a failed boot, read `$EMU_NAME.log` there.
- Every boot is cold (`-no-snapshot`); installed apps and data persist, RAM state doesn't. Graphics are software (SwiftShader), so animations are slow.
- The scripts pin their own serial. Your own `adb` calls are not: a USB phone is often attached, so always `export ANDROID_SERIAL=emulator-<port>` or pass `-s`.
- From the guest, the host's loopback is `10.0.2.2`; prefer `adb reverse tcp:N tcp:N`.

## Sharing malt

Several sessions use malt's emulators at once, and two emulators plus Gradle daemons can crash it.

- Hold the lock from boot to shutdown: `flock ~/.local/state/android-emu/device.lock bash -c 'emu-up && <tests>; emu-down'` (`flock -n` to fail instead of waiting).
- Use the project's own port: airlock 5554/5560, Blot 5556/5558, depot 5562. A new project picks an unused even port and adds it to the list in DEV_GUIDE.md.
- Gradle builds may run any time; avoid heavy ones while another session holds the lock.
- Never touch the Car Thing (`8559R18RQ119` on USB) with adb.

## In another project's flake

Add `inputs.android-emu.url = "git+file:///home/soham/dev/android-emu";` and put `android-emu.packages.${system}.{sdk,emu-up,emu-down,emu-shot}` plus `pkgs.jdk17` in the dev shell, with `ANDROID_HOME`/`ANDROID_SDK_ROOT` set to `${sdk}/libexec/android-sdk`. The full snippet is in DEV_GUIDE.md, "Using the flake from another project".

- Other API levels: `android-emu.lib.mkEmu { inherit system; apiLevels = [ "35" "31" ]; }`, then `EMU_API=31 emu-up`.
- Don't make it follow the project's nixpkgs: another revision means another multi-GB SDK.
- The SDK is a read-only store path. Keep `compileSdk` and `buildToolsVersion` to what the flake ships (35, `35.0.0`) or add them to the flake; Gradle can't install into it.
- Point AGP at the SDK's patched aapt2: `GRADLE_OPTS = "-Dorg.gradle.project.android.aapt2FromMavenOverride=${sdkRoot}/build-tools/35.0.0/aapt2";`.
- `aapt2`, `apksigner` and `zipalign` are not on `PATH`; use `$ANDROID_HOME/build-tools/35.0.0/`.
