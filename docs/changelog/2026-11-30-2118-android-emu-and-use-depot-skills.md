# Skills for the Android emulator and depot

- android-emu runs the headless emulator from `~/dev/android-emu`: the `emu-*` scripts and their settings, pinning `adb` to the emulator's serial, malt's shared lock and per-project ports, and pulling the SDK into another project's flake. It points to the flake's README and DEV_GUIDE for the rest.
- use-depot ships apps through depot (`~/dev/depot`): an eight-step checklist for wiring an app (flake, Gradle, app ids, signing, the "Check for updates" item, notifications, platform), publishing with `depot-publish`, testing an update on an emulator, and asking before touching depot's server or proxy. It points to depot's README and PROTOCOL for the snippets.
- use-depot says release and debug builds are separate apps that each update only from their own id, that depot refuses an id whose `.debug` suffix doesn't match the build type, that both may share a signing key, and that an emulator test must publish the build type that is installed.
