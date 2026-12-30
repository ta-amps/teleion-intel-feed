# Offline 3D, Media, Optics & Archival Verification Matrix (2026-12-30)

Cross-repository synthesis of 8 MIT-licensed, `$0` offline creative-pipeline and archival verification repositories (`ta-amps/kiln-spectral-pbr`, `ta-amps/truepeak-phonk-dsp`, `ta-amps/blend-camera-bridge`, `ta-amps/camera-optics-lab`, `ta-amps/surface-relief-pass`, `ta-amps/panel-form-mm`, `ta-amps/zipstream-checkpoint`, and `ta-amps/vault-snapshot-pack`) verified live on `2026-12-29` across Node `v22.23.3`, Python `3.9.6` / `3.11`, Three.js `0.180.0`, and SQLite `3.50.4`.

## Consolidated Verification & Threshold Matrix

| Repository | Pipeline Stage | Measured Accuracy / Error Reduction | Hard Production Gate / Threshold | Verification Coverage |
| --- | --- | --- | --- | --- |
| `kiln-spectral-pbr` | Single-crop 6-channel seamless PBR texture synthesis (zero npm deps) | Cuts `red_brick_03` error from `36.09` to `6.80` (`512 px`) and `6.40` (`1024 px`), `bark_brown_02` `20.36` to `5.71`, `rock_boulder_dry` `12.32` to `2.71`; `0`-byte SHA-256 cyclic UV shift error across all `6` channels | Tangent-normal error `0.006403` vs `0.007` gate; `56`-band directional spectrum + `65`-quantile luma fit | `6` offline CC0 checks on Node `v22.23.3` |
| `truepeak-phonk-dsp` | Streaming-safe AAC true-peak & mono-bass mastering | Cuts `256 kbps` AAC true-peak overshoot from `-0.9 dBTP` to `-1.3 dBTP` in `3` iterations (`2` `150 ms` Hann notches) with `0.0 LU` drift; `98 Hz` mono-bass cuts mono collapse from `11.29 dB` to `4.38 dB` | `<= -1.05 dBTP` ceiling and `<= 0.25 LU` drift (`-14.0 LUFS` target, `4x` `192 kHz` oversampling) | `16` YAML presets verified (`0` errors) |
| `blend-camera-bridge` | Blender-to-Three.js evaluated camera & VFR cut audit | Max UV parity `1.065e-7` (`96` perspective frames at `24 fps`) and `1.372e-7` (`7` NTSC `30000/1001` perspective-to-ortho frames); `1.00` cut F1; catches `80 ms` VFR cut drift (`400 ms` exact vs `320 ms` nominal) | UV error `< 2e-5`; `--disable-autoexec` safe Blender evaluation; pan/tilt/roll/zoom within `0.009` units | `18` automated tests |
| `camera-optics-lab` | Offline cinema sensor gate, DoF & shutter motion blur | `288` Three.js projections within `1e-9`; `96` Blender samples within `1e-6`; `50 mm` `f/2.8` at `10 m` / `24 fps` `180`-deg shutter = `20.8333 ms` exposure, `8.2716 m`–`12.6414 m` DoF (`47.669 m` hyperfocal), `66.6667 px` vs `50.0 px` (`75%`) smear | Reject vertical FOV outside `20` to `72` degrees (`1,296` handoffs); `35 mm` `f/2.8` probe `0.9765 px` vs `<= 1.0 px` gate | `9` automated tests |
| `surface-relief-pass` | Pre-decode WebGL GLB safety gate & reversible geometry/VRAM budgets | Adds `+10,262` vertices / `+20,160` triangles within `20,500`-tri / `1.08 MB` budget; bounds silhouette radial error to `0.16 px` (Studio) vs `0.48 px` (Light) | Block GLBs over `64 MiB`, `2,500` meshes, `5,000` nodes, `8,192 px`/side, `56` MP total, `12,000,000` accessor elements, remote URIs, or cyclic graphs; mobile `46,000` tris / `5 MiB` vs studio `220,000` tris / `20 MiB` | `53` tests on Node `v22.23.3` + Three.js `0.180.0` |
| `panel-form-mm` | Parametric m-to-mm craft hull generator & Loop-subdivision crease adjuster | Cuts box max dihedral from `90.0` deg to `28.08` deg (`p95 22.57` deg) and planar panels from `57.41%` to `0.03%` in `1.85 s`; holds `auto_coupe_gt` (`12,160` tris) to `14.98` deg max smooth dihedral (median `1.29` deg) | Reject `openEdges > 0`, `foldScale < 1.0`, or `smoothZoneMaxDihedralDeg >= 22` deg; `12` watertight presets (`0` open/non-manifold edges, Euler `2`, `0.6`–`2.5 mm` relief) | Full `node --test` across `12` presets in `5` families |
| `zipstream-checkpoint` | Zero-duplicate multi-GB HTTP 206 ZIP streaming & APFS clone compaction | `0` duplicate stored-media bytes, `100%` SHA-256 identity on `512 KiB` HTTP 206 chunks; APFS `clonefile()` saves `200,000` bytes on `>= 4,096`-byte duplicates | `fsync` every `8 MiB`, abort exit code `2` below `2.5 GiB` free space, reject symlinks/multi-links, publish via `os.link` / `renamex_np` / `renameat2`, `30`-second SQLite busy timeout | `19` isolated tests on Python `3.9.6` + macOS APFS |
| `vault-snapshot-pack` | Encrypted `WZ_AES-256` live WAL SQLite + file archive batches | `4,096`-page online `db.backup()` + `VACUUM` + `PRAGMA quick_check` + `2 MiB` read-back decrypt SHA-256 verification | `190,000,000`-byte (`190 MB`) & `2,000`-file batch caps, SHA-256 dedup `>= 200,000` bytes (`200 KB`), `O_NOFOLLOW`, abort below `3,500,000,000` bytes (`3.5 GB`) free disk or mid-read mutation | Verified on Python `3.11` + SQLite `3.50.4` |

## Practical Pipeline Decision Rules

1. **Audio & Video Delivery**: Normalize to `-14.0 LUFS` with `4x` oversampled true-peak ceiling `<= -1.05 dBTP` (`truepeak-phonk-dsp`) because `-5.7 dBTP` WAV masters still clip to `-0.9 dBTP` after `256 kbps` AAC encoding; always audit variable-frame-rate cuts with exact timestamps (`blend-camera-bridge`) to catch `80 ms` nominal-fps drift.
2. **WebGL & 3D Asset Ingestion**: Gate untrusted GLB uploads before decode at `64 MiB` / `56` MP / `12,000,000` accessor elements (`surface-relief-pass`), enforce `smoothZoneMaxDihedralDeg < 22` deg and `0` open edges (`panel-form-mm`), and keep Three.js/Blender camera projections within `2e-5` UV parity (`blend-camera-bridge`, `camera-optics-lab`).
3. **Crash-Safe Media Archival**: Never write unverified archives over live backups; require `>= 2.5 GiB` to `3.5 GB` free-space preflight checks, `O_NOFOLLOW` symlink rejection, online `4,096`-page SQLite `db.backup()`, and read-back SHA-256 verification before atomic promotion (`zipstream-checkpoint`, `vault-snapshot-pack`).

## Source Repositories

- `https://github.com/ta-amps/kiln-spectral-pbr`
- `https://github.com/ta-amps/truepeak-phonk-dsp`
- `https://github.com/ta-amps/blend-camera-bridge`
- `https://github.com/ta-amps/camera-optics-lab`
- `https://github.com/ta-amps/surface-relief-pass`
- `https://github.com/ta-amps/panel-form-mm`
- `https://github.com/ta-amps/zipstream-checkpoint`
- `https://github.com/ta-amps/vault-snapshot-pack`
