# Changelog

## v0.2.4 (portrait control fix)
- Fix portrait D-pad mapping: `wswan_rotate_keymap = "enabled"` for 29 portrait games only.
- Retain Auto for all 171 landscape games and preserve all 200 CFG files.
- Representative hardware tests confirmed; standalone RetroArch control residue remains a known limitation.
- Full patch and incremental 29-OPT patch; no private profile values, APK or firmware changes.

## v0.2.3 (public candidate)
- Consolidated tested horizontal/vertical override patterns for 200 ROM basenames.
- Removed personal profile fields from public OPT files.
- Added local, non-destructive merge/generation tool, English/Japanese instructions and tests.
- Four previously held titles received settings; Taikyoku Igo has settings but was not playable with the local damaged ROM.
- Experimental v0.3 Dawn modifications are excluded.
