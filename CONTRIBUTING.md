# Submitting a mod

Thanks for building something! Listing is free, and changes are reviewed by hand.

## Steps

1. **Release your mod.** You need a public GitHub repository with a published release (not a draft) that has your mod
   zip attached. Build that zip with the mod manager's packer:
   ```powershell
   tools/pack-mod.ps1 -Manifest backstage-mod.json -Plugin path/to/YourMod.dll -Out dist
   ```
   This produces `<id>-<version>.zip` with `backstage-mod.json` at the root and your DLL under `plugins/`.
2. **Point the update checker at it.** Set `"updates": { "github": "you/your-repo" }` in `backstage-mod.json`.
   The mod manager then offers updates to players automatically.
3. **Fork this repo and add an entry** to `mods.json`. Put it at the end of the list; the README table is sorted
   for you.
   ```json
   {
     "id": "yourname.coolmod",
     "name": "Cool Mod",
     "author": "yourname",
     "category": "gameplay",
     "description": "One or two sentences: what it does and how to open it (e.g. press F4).",
     "repo": "yourname/cool-mod",
     "license": "MIT",
     "requires": ["backstagepass.modmanager"],
     "tags": ["practice", "ui"]
   }
   ```
   - `id`: the same id as in your `backstage-mod.json`.
   - `category`: one of `core`, `songs`, `tools`, `gameplay`, `visual`, `modes`, `other`.
   - `requires`: ids of other listed mods yours needs. Every mod needs `backstagepass.modmanager`.
   - `install`: leave it out. It's `setup` only for mods with their own installer.
4. **Regenerate the table:** run `python tools/modlist.py readme`. Before opening the PR, also run
   `python tools/modlist.py check` and fix anything it reports.
5. **Open a pull request** and fill in the checklist. CI runs the same check. A maintainer will download and install
   your release before merging.

To update an entry (description, repo move, new dependency), open another PR. You don't need a PR for new versions:
players get those straight from your GitHub releases.

## Requirements

A mod is listed only if all of these hold. A listed mod that stops meeting them can be delisted.

### Source and releases
- **Open source.** Use a public repository with an [OSI-approved license](https://opensource.org/licenses). The
  release must be buildable from that source.
- **Proper releases.** Publish releases, not drafts, each with a `.zip` attached. The zip has `backstage-mod.json`
  at its root with your `id`, a semantic `version` that matches the release tag (`v1.2.0` ↔ `1.2.0`), and
  `plugins` listing your DLLs.
- **Unique id.** Use your own `name.modname`. Don't reuse another mod's id or plugin GUID.
- **A README** saying what the mod does, how to use it, what it changes, and any known issues.

### Fair play and online
- **No online cheating.** A mod must not change scores, accuracy, timing windows, input, unlocks or progress in a way
  that reaches leaderboards, online matches, stats uploads or other players. Mods that change gameplay must keep
  their effects offline, for example by blocking score submission while active, as the song loader does.
- **No harming other players** or online services: no spam, no flooding, no tampering with other players' sessions.

### Game content and copyright
- **No game files.** Don't include, extract, decrypt or redistribute the game's assets, audio, licensed songs,
  code or decompiled sources, and don't bypass DRM or content protection. Reading game types at runtime with
  BepInEx/Il2CppInterop is fine. Shipping a decompiled dump is not.
- **No copyrighted content you don't have rights to**, such as songs or charts. Mods that load the player's own files
  are fine.
- **Don't look official.** Don't use the game's name or logos as your mod's name or icon, and don't claim to be made
  or endorsed by its developers or publishers.

### Safety and privacy
- **No malware, miners, ads or hidden behaviour.** No obfuscated code.
- **Network use must be declared.** Say in your README which hosts the mod contacts and why. It must never collect
  personal data or telemetry without opt-in.
- **No auto-downloading code.** Mods must not download or run executables or DLLs at runtime. Updates go through the
  mod manager and your GitHub releases.
- **Don't damage saves.** Never delete or corrupt the player's saves, settings or songs. Back up before you rewrite
  player files.

### Quality
- It loads on the current game version with the current mod manager, and it doesn't break the game when disabled
  or removed.
- Mods that stop working on a new game version may be marked *unmaintained*. Ones that are still broken after a
  reasonable time may be delisted.

## Review

A maintainer checks the entry, reads through the source for the points above, runs
`python tools/modlist.py online <id>`, and installs the release in the game. Questions or problems are raised on your
PR. Maintainers may decline or delist a mod that harms players or the community, even if it isn't covered above, and
will explain why.
