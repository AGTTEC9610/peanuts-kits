# Destroy All Humans! (01009E701356A000)

## Status
Tested on Android (Samsung Galaxy S24 Ultra, Turnip 27 R2) on v65536: runs at 60 fps across multi-hour play with no crashes or visual issues observed. System driver crashes at launch.

## Tested on
- Samsung Galaxy S24 Ultra (Android 17, 11,085 MiB RAM) — Turnip 27.0.0-R2 (Adreno 750, Vulkan 1.4.367, v65536 `main=72e8f20ebbdba29611a737a5e76006dc`): 59.8 fps median (61.2 max), p50 16.63 ms, memory 2,643 MiB median / 2,780 MiB peak, GPU 1,116 MiB median / 1,523 MiB peak, 37,790 shaders (229.7 MB library), multi-hour play with no crashes, temperatures ≤ 42 °C.
- Samsung Galaxy S24 Ultra — System driver: crashed at launch.

## Builds
- v0 (1.0.0): main=7a4bd7bd8c9388fafdc4346a50d181e2, subsdk0=535249a546887cac875a099e9c8ef367, sdk=b39add63421be525d352e576dab438d3
- v65536 (1.0.1): main=72e8f20ebbdba29611a737a5e76006dc, subsdk0=535249a546887cac875a099e9c8ef367, sdk=b39add63421be525d352e576dab438d3

## Notes
- `ue_texture_pool 1500` raises Unreal Engine's `r.Streaming.PoolSize` from Switch's 350 MB default to 1500 MB, resolving low-resolution texture streaming LODs on the moon billboard and spaceship.

## Open
- Verify exact display version strings and fill `mem_used` / heap behavior if measured.
