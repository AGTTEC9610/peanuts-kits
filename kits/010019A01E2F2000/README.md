# Metroid Prime 4: Beyond (`010019A01E2F2000`)
<!-- games table row: sdk=19.3.15 | engine=Retro Studios' engine -->

Update v131072 (display version provisional), SDK 19.3.15, Retro Studios' engine (.pak archives, MaterialArchive.arc), NVN. Modules `main`, `subsdk0` (the SDK movie library) and `sdk`. RomFS is 445 files, 26.23 GB.

Played on a Galaxy Tab S9+ (Snapdragon 8 Gen 2, 12 GB, Turnip): builds and plays through the opening to the first boss; character models can start transparent while textures load, fine on the second run. The post-boss FMV crashed in main+0x115a2c (the frame-time list pop with an empty list); profile/patches.tsv guards that pop, not yet device-verified. Memory rows follow Metroid Prime Remastered and the survey's provisional keys. 259,989 shaders split (129,992 vertex, 129,972 pixel, 19 geometry, 6 compute; 129,972 variation pairs): worlds 124,094, preload 110,994, other 24,805, ui 96.
