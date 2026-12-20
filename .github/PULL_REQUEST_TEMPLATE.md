## Mod

- Repository:
- Release being listed:
- New listing / update to an existing entry:

## Checklist

- [ ] The repository is public and has an OSI-approved license
- [ ] A published release has a `.zip` with `backstage-mod.json` at its root (id matches, version matches the tag)
- [ ] `updates.github` in `backstage-mod.json` points at this repository
- [ ] The README says what the mod does, how to use it, and which hosts it contacts (if any)
- [ ] It doesn't change anything that reaches leaderboards, online play or stats, or it blocks those while active
- [ ] It contains no game files, extracted or decompiled game content, or copyrighted songs/charts
- [ ] It doesn't download or run code at runtime, and has no telemetry without opt-in
- [ ] I ran `python tools/modlist.py readme` and `python tools/modlist.py check`
- [ ] I tested it on the current game version with the current mod manager
