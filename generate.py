#!/usr/bin/env python3
"""Generate ONE35 per-game overrides offline; never modify the input directory."""
import argparse, json, re
from pathlib import Path

DATA = Path(__file__).with_name("titles.json")
KEYS = {
    "cfg": {"aspect_ratio_index", "video_rotation", "menu_swap_ok_cancel_buttons"},
    "opt": {"wswan_60hz_mode", "wswan_frameskip", "wswan_frameskip_threshold", "wswan_gfx_colors", "wswan_language", "wswan_mono_palette", "wswan_rotate_display", "wswan_rotate_keymap", "wswan_sound_low_pass", "wswan_sound_sample_rate"},
}

def render(values, existing=""):
    # Replace managed keys, preserving other settings and comments from a local backup.
    lines = [line for line in existing.splitlines() if not ((m := re.match(r"^\s*([A-Za-z0-9_]+)\s*=", line)) and m[1] in values)]
    lines += [f'{k} = "{v}"' for k, v in sorted(values.items())]
    return "\n".join(lines) + "\n"

def generate(out, existing=None, selected=None):
    data = json.loads(DATA.read_text(encoding="utf-8"))
    names = sorted(data) if selected is None else list(dict.fromkeys(selected))
    unknown = set(names) - data.keys()
    if unknown:
        raise ValueError("Unknown exact title(s): " + ", ".join(sorted(unknown)))
    out = Path(out).resolve()
    existing = Path(existing).resolve() if existing else None
    if existing and not existing.is_dir():
        raise ValueError("Existing settings folder not found")
    if existing and (out == existing or existing in out.parents or out in existing.parents):
        raise ValueError("Output must be separate from the input directory")
    # Refuse an existing output path; do not overwrite anything.
    out.mkdir(parents=True, exist_ok=False)
    dest = out / "Beetle WonderSwan"
    dest.mkdir()
    for name in names:
        if not name or name in {".", ".."} or any(c in name for c in ("/", "\\", "\x00")):
            raise ValueError("Unsafe title")
        for ext, keys in KEYS.items():
            values = data[name][ext]
            if set(values) != keys or any(not isinstance(v, str) or any(c in v for c in '\r\n"') for v in values.values()):
                raise ValueError("Unexpected settings in title database")
            filename = f"{name}.{ext}"
            original = ""
            if existing and (existing / filename).is_file():
                original = (existing / filename).read_text(encoding="utf-8-sig")
            (dest / filename).write_text(render(values, original), encoding="utf-8")
    return len(names) * 2

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output", required=True, help="New output directory (must not exist)")
    p.add_argument("--existing", help="Optional local backup of the Beetle WonderSwan folder; preserve unmanaged keys")
    p.add_argument("--title", action="append", help="Exact ROM basename; repeat to select several titles")
    a = p.parse_args()
    try:
        n = generate(a.output, a.existing, a.title)
    except (OSError, ValueError) as e:
        p.exit(1, f"Error: {e}\n")
    print(f"Generated {n} files; original settings unchanged.")

if __name__ == "__main__":
    main()
