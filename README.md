# Backstage Pass Mods

A community list of mods for the game, installed with the
[Backstage Pass Mod Manager](https://github.com/Codewow/backstage-pass-mod-manager).

**New here?**
1. Install the mod manager: download `BackstagePass-Setup-<version>.zip` from
   [its latest release](https://github.com/Codewow/backstage-pass-mod-manager/releases/latest), extract it and run
   `Install.bat`.
2. For each mod you want, download its `.zip` from the **download** link below and drop it, still zipped, into the
   game's `Mods` folder.
3. Start the game. Manage mods in game with **F10**, or from **Backstage** on the Home Screen.

Mods listed here are made by their authors, not by this list. They meet the [listing requirements](CONTRIBUTING.md#requirements)
when added, but nobody can promise a mod is bug-free. Only install mods you trust, and keep backups of your songs and
charts.

## Mods

<!-- mod-table:begin -->
### Core

| Mod | Description | Author | Needs |
|---|---|---|---|
| [Backstage Pass Mod Manager](https://github.com/Codewow/backstage-pass-mod-manager)<br>[download](https://github.com/Codewow/backstage-pass-mod-manager/releases/latest) | Installs and manages Backstage mods: drop mod zips into the Mods folder, enable/disable, settings, updates, and the in-game Backstage menu. Install this first. | Codewow | - |

### Songs

| Mod | Description | Author | Needs |
|---|---|---|---|
| [Backstage Pass (song loader)](https://github.com/Codewow/backstage-pass)<br>[download](https://github.com/Codewow/backstage-pass/releases/latest) | Play your own Clone Hero-format songs: guitar, bass, drums, keys, vocals and generated gamepad charts, with album art, lip sync and venue light shows. Custom songs stay offline. | Codewow | Backstage Pass Mod Manager |
| [Backstage Pass Song Browser](https://github.com/Codewow/backstage-pass-song-browser)<br>[download](https://github.com/Codewow/backstage-pass-song-browser/releases/latest) | Search the Chorus Encore chart database in game (F7) and download charts into your songs folder. Rate-limited and polite to the site; nothing personal is sent. | Codewow | Backstage Pass Mod Manager, Backstage Pass (song loader) |

### Tools

| Mod | Description | Author | Needs |
|---|---|---|---|
| [Backstage Pass Chart Editor](https://github.com/Codewow/backstage-pass-chart-editor)<br>[download](https://github.com/Codewow/backstage-pass-chart-editor/releases/latest) | In-game chart editor for your own songs: guitar, bass, keys, drums and vocals against the real audio; merge duplicate copies; saves notes.chart / notes.mid. | Codewow | Backstage Pass Mod Manager, Backstage Pass (song loader) |
| [Backstage Pass Quick Filters](https://github.com/Codewow/backstage-pass-quick-filters)<br>[download](https://github.com/Codewow/backstage-pass-quick-filters/releases/latest) | Filter chips on the Quickplay song list that update it at once: custom/downloaded, recently added, part, difficulty, played, favourites, charter, text, decade and length. | Codewow | Backstage Pass Mod Manager |
| [Backstage Pass Venue Builder](https://github.com/Codewow/backstage-pass-venue-builder)<br>[download](https://github.com/Codewow/backstage-pass-venue-builder/releases/latest) | Build the venue show for your custom songs (F9): lighting, moods, camera cuts, spotlights and effects on a timeline, live during the song or from the menus. | Codewow | Backstage Pass Mod Manager, Backstage Pass (song loader) |

### Gameplay

| Mod | Description | Author | Needs |
|---|---|---|---|
| [Backstage Pass Slow Practice](https://github.com/Codewow/backstage-pass-slow-practice)<br>[download](https://github.com/Codewow/backstage-pass-slow-practice/releases/latest) | Practice songs down to 10% speed (the game stops at 75%), in practice mode and the song speed slider. Below 75% songs are offline only: no scores, stats or progress. | Codewow | Backstage Pass Mod Manager |

### Visual

| Mod | Description | Author | Needs |
|---|---|---|---|
| [Backstage Pass Highway Focus](https://github.com/Codewow/backstage-pass-highway-focus)<br>[download](https://github.com/Codewow/backstage-pass-highway-focus/releases/latest) | Resize and move note highways on your own screen: make your own highway bigger and shrink online band members' highways. Visual only. | Codewow | Backstage Pass Mod Manager |

### Game modes

| Mod | Description | Author | Needs |
|---|---|---|---|
| [Backstage Pass World Tour](https://github.com/Codewow/backstage-pass-world-tour)<br>[download](https://github.com/Codewow/backstage-pass-world-tour/releases/latest) | A world-tour career mode for your custom songs: pick a home country on the map, choose your band's characters and play setlists city by city, with fans, money, a crew, a rival band and gig events. Offline only, with its own save. | Codewow | Backstage Pass Mod Manager, Backstage Pass (song loader) |
<!-- mod-table:end -->

## Add your mod

Open a pull request that adds your mod to [`mods.json`](mods.json). See **[CONTRIBUTING.md](CONTRIBUTING.md)** for the
steps and the requirements. New to modding? Start with the
[modding guide](https://github.com/Codewow/backstage-pass-mod-manager/blob/main/docs/modding-guide.md) and its
example mod.

## Report a problem with a listed mod

- Bugs in a mod go to that mod's own repository.
- Report a listed mod here, with a [report issue](../../issues/new?template=report-mod.yml), if it:
  - breaks the requirements (for example cheats online or bundles game files);
  - is malicious;
  - is abandoned and broken.

## For tools

[`mods.json`](mods.json) is the machine-readable list. Its format is described by
[`schema/mods.schema.json`](schema/mods.schema.json), and `format` changes only when it would break readers.

Raw URL: `https://raw.githubusercontent.com/Codewow/backstage-pass-mods/main/mods.json`

## License

The list, schema and tools are MIT licensed (see `LICENSE`). Each mod has its own license.

Unofficial community project, not affiliated with or endorsed by the game's developers or publishers.
