Pinned on Godot 4.8.0 Stable

Double precision build: engine, templates and every GDExtension must be compiled with `precision=double`

## Requirements
- scons, gcc, mold (set in `custom.py`)
- mingw-w64 (Windows templates only)
- Steamworks SDK 1.65 (GodotSteam v4.24 requires 1.65+)

## Submodules
- [Godot Steam](https://codeberg.org/godotsteam/godotsteam) v4.24
- [Godot Voxel](https://github.com/Zylann/godot_voxel) v1.7

## Cloning
1. `git clone <this_fork_url>`
2. `git checkout custom_build`
3. `git submodule update --init` (skipping it still builds, silently without both modules)

## Steam SDK
1. [Download at Steamworks](https://partner.steamgames.com/)
2. Copy `sdk/public/` and `sdk/redistributable_bin/` to `modules/godotsteam/sdk/`

## Building
- `scons profile=custom_editor.py` (editor)
- `scons profile=custom_release_linux.py` (Linux release template)
- `scons profile=custom_release_windows.py` (Windows release template)

After building editor (once per clone or SDK update):
- `cp modules/godotsteam/sdk/redistributable_bin/linux64/libsteam_api.so bin/`

Exported games need Steam library next to executable:
- Linux: `libsteam_api.so`
- Windows: `steam_api64.dll`

## Updating Godot
1. Pull rebase new upstream stable tag into `custom_build`
2. Move both submodules to tags supporting that Godot version (`git -C modules/<module> checkout <tag>`, then `git add modules/<module>`)
3. Check GodotSteam release notes for required Steamworks SDK version, replace `modules/godotsteam/sdk/` contents if newer
4. Rebuild editor and templates
5. Follow Godot-SQLite "After updating Godot" steps
6. Update versions in this file

## Godot-SQLite
Upstream [Godot-SQLite](https://github.com/2shady4u/godot-sqlite) has no double precision release, using [my fork](https://github.com/Leonardo-Ma/godot-sqlite/tree/double-precision)'s double-precision branch

### After updating Godot
1. `./godot.linuxbsd.editor.double.x86_64 --headless --dump-extension-api` (writes `extension_api.json` in current folder)
2. Rename to `extension_api_double.json`, replace it in fork root
3. Commit, push, run "All Builds" workflow
4. Update fork commit above

### Installing in game project
1. Copy `demo/addons/godot-sqlite/` to `res://addons/godot-sqlite/` (only that folder, `demo/` has its own `project.godot` and is ignored if copied whole)
2. Download artifacts from latest successful "All Builds" run in fork's GitHub Actions (Actions tab → run → Artifacts) and unzip into `res://addons/godot-sqlite/bin/`:
   - `linux-x86_64-f64-template_debug`
   - `linux-x86_64-f64-template_release`
   - `win-x86_64-mingw-f64-template_debug`
   - `win-x86_64-mingw-f64-template_release`
3. Project Settings → Plugins → enable Godot-SQLite
4. Restart editor, check `SQLite` in Help → Search Help