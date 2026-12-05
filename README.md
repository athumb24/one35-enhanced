# ONE35 Enhanced · v0.2.4

> [!WARNING]
> **Known limitation:** After leaving a portrait game in Dawn, standalone RetroArch may retain rotated controls or an incorrect confirm button. This update fixes in-game portrait controls, not the session reset issue. Back up before installing.

Unofficial WonderSwan / WonderSwan Color configuration patch for MagicX ONE35. [日本語](README_JP.md)

Fixes incorrect initial orientation, squashed video after SELECT rotation, off-centre video and inconsistent RetroArch menu confirmation buttons. No firmware, launcher, emulator binary, BIOS or game ROM is included or modified.

## Download

[Latest v0.2.4 release and ZIP files](https://github.com/athumb24/one35-enhanced/releases/tag/v0.2.4). New users: use the full patch. Existing v0.2.3 users: use the 29-OPT incremental patch (back up or merge your existing settings first). Do not install v0.2.3.

## Compatibility and limits

Developed on ONE35 with Dawn 1.02(5), RetroArch 1.20.0 and Beetle WonderSwan. Representative games were tested on hardware; **not all 200 entries have been individually tested**. There are 171 horizontal and 29 vertical entries, including one title with an unreadable local ROM (Taikyoku Igo), for which gameplay was not verified. MobileWonderGate communication is not addressed. Other firmware, different ROM filenames and games changing orientation during play may need manual adjustments. The database is a fixed list, not automatic detection of new titles.

| Setting | Horizontal | Vertical |
|---|---|---|
| Aspect ratio | Core Provided (22) | 1:1 PAR (21) |
| Video rotation | 0° | 90° |
| Display Rotation | Manual | Manual |
| Rotate Button Mappings | Auto | Portrait (`enabled`) |
| Menu confirm on ONE35 | A | X |

## v0.2.4 validation

Representative hardware checks: GunPey (WS), GunPey EX (WSC), SELECT rotation, settings persistence after exit/relaunch and FF horizontal controls. Horizontal Auto remains unchanged. The 29 portrait entries now use Portrait. Not all titles were tested individually.

## Install safely

1. Exit RetroArch and Dawn. Back up your existing RetroArch configuration directory and Dawn settings. Keep a copy away from the device.
2. Confirm the configuration directory in RetroArch under Settings > Directory > Config. On the tested device the standard directory was `/storage/emulated/0/RetroArch/config/`. Do not change this path solely to install the patch.
3. In Settings > Configuration, enable automatic override loading and automatic content-specific core options. Keep the working video driver (Vulkan was used in testing). In Settings > Video > Scaling, set all four viewport X/Y biases (landscape and portrait) to 0.50 if centering is incorrect. Back up before saving any global settings; they may affect other cores.
4. Copy the contents of the patch's `Beetle WonderSwan` folder into the existing core configuration folder of that name. Match each override basename exactly to RetroArch's loaded content name. Do not replace the entire directory. If you have existing game settings, use the optional merge tool below rather than overwriting them with the static patch.
5. In Dawn, set the game's Rotation to horizontal or vertical according to `titles.json`. The patch does not alter Dawn or its rotation database. Test one horizontal and one vertical title first, then the remaining titles. Confirm SELECT rotation, controls, A/X confirmation, exit/relaunch, and a device reboot.

### Optional offline merge/generator (Python 3.8+)

Run from the extracted repository folder on Mac/Windows/Linux:

```sh
python3 generate.py --output output --existing "/path/to/Beetle WonderSwan" --title "GunPey (Japan)"
```

Omit `--title` to generate all 400 files. Omit `--existing` to generate clean files. Output must be a new directory. Only managed settings are changed in the copies; other keys in existing game files (including your personal settings) are kept locally. **Do not upload merged output or your backup.** No files on the device are written automatically. The static patch excludes personal profile settings; using it to replace existing OPT files may reset other options, hence the merge recommendation.

Run tests: `python3 -m unittest -v`.

### Restore

Exit both apps, remove only newly added files and restore overwritten files from your backup. Restore global RetroArch settings or Dawn rotation settings only if you changed them. Do not delete saves or ROMs. Confirm the active override and options in Quick Menu before investigating failures.

## Reporting issues

Include firmware, RetroArch/core versions, game basename, Dawn rotation, display rotation, aspect ratio, video rotation and steps to reproduce. Do not attach ROMs, personal configuration dumps, account information, save files or screenshots with private information.

## Credits and scope

Independent configuration project. Not affiliated with MagicX, Bandai, Libretro or Mednafen. See [CREDITS.md](CREDITS.md). MIT applies to the original generator code only; third-party software retains its own licenses. Game names are identifiers. See [CHANGELOG.md](CHANGELOG.md).
