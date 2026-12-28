# Zombie Army 4: Dead War (`01000BF0152FA000`)

Rebellion's Asura engine (NintendoSDK `13_3_0`, 64-bit).

## Versions

- `v0` (`1.0.0`): `main=da29140beeff4a89b9008918a3b8d957`, `subsdk0=7e9f31f59e001cf5d9b546ffb233f480`, `sdk=2bf3519216f5b9d3e8ce26863c2e98b6`
- `v65536` (`1.1.0`, package): `main=cec15ed08aa674444453adf676027ac7`, `subsdk0=7e9f31f59e001cf5d9b546ffb233f480`, `sdk=2bf3519216f5b9d3e8ce26863c2e98b6`
- 18 DLCs (`01000BF0152FB0C9`–`01000BF0152FB0D1`, `01000BF0152FB12D`–`01000BF0152FB135`)

## Shaders

- `misc/ChunkedLIRAData.asr` (`AsuraZsb` + zstd frame) via `packer/formats/ssr_asura.py`, plus 2 GLSLC shaders in `main` (6,850 shaders total in `v65536`; 19 `v65536`-only pixel shaders in `shader_optional.tsv`).

## What it needs

- `DM_NVN_CMD_OVERFLOW_HOST=1` (`option` + `recommend` in `game.tsv`, `baseline 2`): the game records its static G-buffer `SetRenderTargets` setup once at load into a small guest command slot and `CALL`s it every frame. Because the host's command records are larger than hardware commands, the slot overflows into the per-frame command ring and gets overwritten, leaving the main geometry pass depth-only (`ncolor=0`) while deferred lighting samples a frozen G-buffer.

## Status

- **Playable** on Samsung Galaxy S24 Ultra (`SM-S928B`, Adreno 750):
  - **Turnip `v27.0.0-R4` (`DM_VK_DRIVER`):** boots and plays through street combat at **30.0–30.1 fps** (`33.2–33.3 ms` frame time) with **0 `[RED]`** or `[YELLOW]` engine errors across 21,900+ frames.
  - **Qualcomm system driver:** tested for ~10 minutes with no graphic glitches (lower frame rate than Turnip).
