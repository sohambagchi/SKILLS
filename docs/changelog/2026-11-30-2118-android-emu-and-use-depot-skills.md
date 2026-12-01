# Skills for the Android emulator and depot

- android-emu runs the headless emulator from `~/dev/android-emu`: the `emu-*` scripts and their settings, pinning `adb` to the emulator's serial, malt's shared lock and per-project ports, and pulling the SDK into another project's flake. It points to the flake's README and DEV_GUIDE for the rest.
- use-depot ships apps through depot (`~/dev/depot`): an eight-step checklist for wiring an app (flake, Gradle, app ids, signing, the "Check for updates" item, notifications, platform), publishing with `depot-publish`, testing an update on an emulator, and asking before touching depot's server or proxy. It points to depot's README and PROTOCOL for the snippets.
