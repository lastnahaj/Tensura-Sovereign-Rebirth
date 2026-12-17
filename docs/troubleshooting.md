# Troubleshooting

## General rule

Always report:
- TSR version
- Minecraft version
- NeoForge version
- client or dedicated server
- relevant crash/log section
- whether the problem occurs on a fresh world
- whether the issue reproduces without test/optional mods

## Player problems

### My client cannot join

Confirm your installed pack file and access with staff. Compare the launcher profile and loader with the [Install & Join guide](join.md). The wiki's development target is Minecraft Java 1.21.1, NeoForge 21.1.248, and Java 21. The target does not confirm that a particular public file matches the live realm.

- If you see a mod or registry mismatch, keep your current install intact, record the error, and ask for the exact client profile. Do not add or remove individual mods to make the message disappear.
- If you see an access error, ask staff about current admission. A public download does not grant server access.
- If you hit a timeout or cannot reach the address, report your error and the time it happened through the support route in the [official IGS Discord](https://discord.gg/cYDhqDN82E).

Include the profile or file label, what you did, and the relevant error. Leave out session identifiers and credentials. Keep a copy of saves before reinstalling.

### Quest or menu presentation

The [roadmap](roadmap.md) records an eight-quest first-steps chapter and a FancyMenu/Drippy smoke test on a playable test profile. The full campaign is a separate planned body of work. If your book or menus differ, report the exact pack file and what you can see.

## Server problems

### MineColonies/Tensura behavior
Confirm the pinned MineColonies compatibility branch and required libraries have not been auto-updated independently.

### Missing recipes/items
Check whether TSR intentionally disables redundant Tom's Storage or overlapping content through KubeJS.

### Gear loses data after evolution
This is a release blocker. Record the original item, evolution step, components/upgrades, and resulting item.

### Claim protection failure
Record the exact Tensura skill/action, claim ownership/team relationship, and whether PvP is enabled.

### Performance regression
Capture a spark profile before changing random optimization settings.

### Quest does not detect progress
Do not force-complete it as a permanent fix. The detector/registry/API condition must be verified in the assembled pack.

## Developer problems

Registry construction failures, compatibility patches, and version-specific stack traces belong in [Compatibility Blockers](development/compatibility-blockers.md) and the subsystem phase reports, not in player-facing reference pages.
