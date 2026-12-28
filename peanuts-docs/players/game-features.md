# Per-game features and requirements

<!-- Written by scripts/catalog.py from catalog/games.tsv and the kits. Edit a kit or catalog/games.tsv, not this page. -->

This table covers 520 game kits (514 released, 6 waiting in `dev`). It is generated directly from each kit folder so requirements, features, and tested GPU families stay in sync with the files.

## What app gates mean vs. playtesting

- **Min app / Needs** (`[abi].min_app`, `[abi].needs` from [catalog/features.tsv](../../catalog/features.tsv)): hard app compatibility gates. An older app refuses a kit whose `needs` it lacks. They do not by themselves prove a game is playable.
- **Tested** (`tests.toml`): real Android playtest results on listed devices and GPU drivers ([how far tested](../creators/how-far-tested.md)).

## Requirements and feature tags

- `patches`: kit carries `profile/patches.tsv`.
- `extra-py`: kit carries repository-only Python helper scripts under `extra/`.
- `firmware-fonts`: profile asks for firmware fonts (`needs_firmware_fonts`).
- `guest-vulkan`: profile uses guest Vulkan (`guest_vulkan`).
- `ue-malloc`: profile configures Unreal allocator (`ue_malloc`).
- `d16-pass-end`: profile sets `d16_pass_end` shader keys.
- `qcom-push-desc`: profile configures `push_desc_qcom_old`.
- `ram-saver`: profile sets `ram_saver` auto-default (planned after `pnk-crates` bump).
- `code-word`: profile uses startup `code_word` rows (requires `kit.code_word`).
- `options`: kit defines its own switches (`option`, `option_group`, `option_patch`).
- `recommend`: kit defines recommended settings (`recommend`).
- `fps`: kit carries frame-rate controls (`fps_limit`, `fpslocker`, `fps_modes`, `fps_target`, `fps_lock`).
- `aspect`: kit carries aspect-ratio controls (`aspect`, `aspect_plan`).
- `local-play` / `online-play`: kit carries multiplayer rows.
- `cheats`: kit carries cheat metadata.
- `shaders`: kit carries `shaders/base/` tables.
- `prewarm`: kit carries `seeds/vk_prewarm.bin`.

Machine-readable version: [catalog/game-features.tsv](../../catalog/game-features.tsv).

| Game | Title ID | Catalog | Min app | Needs | Baseline | Tested | Requirements | Features | Tested GPUs |
|---|---|---|---|---|---|---|---|---|---|
| 13 Sentinels: Aegis Rim | `01003FC01670C000` | Released | 0.2.3 | - | - | Experimental | - | shaders | Adreno 740 (turnip) |
| 13 Sentinels: Aegis Rim (Asia) | `01008D7016438000` | Released | 0.2.3 | - | - | Experimental | - | shaders | Adreno 750 (turnip) |
| 13 Sentinels: Aegis Rim (Japan) | `010045C014650000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| 80's OVERDRIVE | `01006B1011B9E000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 830 (qualcomm), Adreno 830 (turnip) |
| Absolum | `0100A83022A22000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Ace Attorney Investigations Collection | `010005501E68C000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Advance Wars 1+2: Re-Boot Camp | `0100300012F2A000` | Released | 0.2.3 | - | - | Experimental | - | fps, shaders | Adreno 740 (turnip) |
| AI: THE SOMNIUM FILES | `010089B00D09C000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| AI: THE SOMNIUM FILES - nirvanA Initiative | `0100713016CCC000` | Released | 0.2.3 | - | - | Supported | - | fps, shaders | Adreno 740 (turnip) |
| Alan Wake Remastered | `0100623017A58000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (qualcomm) |
| Alien: Isolation | `010075D00E8BA000` | Released | 0.2.3 | - | - | Supported | - | fps, shaders | Adreno 830 (turnip) |
| Animal Crossing: New Horizons | `01006F8002326000` | Released | 0.2.3 | - | - | Verified | patches | fps, shaders | Adreno 740, Adreno 740 (turnip) |
| ANIMAL WELL | `010020D01AD24000` | Released | 0.2.3 | - | - | Experimental | - | shaders | Adreno 740 (qualcomm), Adreno 740 (turnip) |
| AO Tennis 2 | `010047000E9AA000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (qualcomm), Adreno 740 (turnip) |
| Apollo Justice: Ace Attorney Trilogy | `010020D01B890000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| ASTLIBRA Revision | `0100F8D01A06E000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| ASTRAL CHAIN | `01007300020FA000` | Released | 0.2.3 | - | - | Supported | patches | fps, aspect, shaders | Adreno 740 (turnip) |
| ASTRONEER | `0100E63013E60000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Atelier Ayesha: The Alchemist of Dusk DX | `0100D9D00EE8C000` | Released | 0.2.3 | - | 3 | Experimental | - | fps, shaders | Adreno 740 (qualcomm), Adreno 740 (turnip) |
| Atelier Ryza 2: Lost Legends & the Secret Fairy DX | `01004D5023B32000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Atelier Ryza 2: Lost Legends & the Secret Fairy DX (Asia) | `01005E9023A14000` | Released | 0.2.3 | - | 1 | Supported | - | fps, shaders | Adreno 750 (turnip) |
| Atelier Ryza: Ever Darkness & the Secret Hideout DX | `0100199023B2E000` | Released | 0.2.3 | - | - | 1.2.0: Untested, 1.0.0: Experimental | - | shaders | Adreno 740 (turnip) |
| Atelier Ryza: Ever Darkness & the Secret Hideout DX (Asia) | `01003B7023A12000` | Released | 0.2.3 | - | 1 | Experimental | - | shaders | Adreno 750 (turnip) |
| Atelier Yumia: The Alchemist of Memories & the Envisioned Land | `0100544020572000` | Released | 0.2.3 | - | 3 | Untested | - | shaders | - |
| Atelier Yumia: The Alchemist of Memories & the Envisioned Land (Japanese version) | `010054A020574000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Baba Is You | `01002CD00A51C000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Balatro | `0100CD801CE5E000` | Released | 0.2.3 | - | - | Broken | - | shaders | Adreno 740 (turnip), Adreno 825 (turnip), Adreno 830 (turnip) |
| BALL x PIT | `010086A022444000` | Released | 0.2.3 | - | - | 1.308: Supported, 1.293: Untested | - | recommend, shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Bastion | `010038600B27E000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 830 (turnip) |
| Batman: Arkham Asylum | `0100E870163CA000` | Released | 0.2.3 | - | 3 | Verified | - | fps, shaders | Adreno 735 (qualcomm), Adreno 735 (turnip) |
| Batman: Arkham City | `01003F00163CE000` | Released | 0.2.3 | - | 3 | Verified | - | fps, shaders | Adreno 735 (qualcomm), Adreno 735 (turnip) |
| Batman: Arkham Knight | `0100ACD0163D0000` | Released | 0.2.3 | - | - | Supported | patches, ue-malloc | options, shaders | Adreno 750 (qualcomm), Adreno 740 (qualcomm), Adreno 750 (turnip), Adreno 740 (turnip) |
| Battle Brothers | `0100C5000F294000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 829 (turnip), Adreno 829 (qualcomm) |
| Bayonetta | `010076F0049A2000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (turnip) |
| Bayonetta 2 | `01007960049A0000` | Released | 0.2.3 | - | - | Supported | - | shaders | - |
| Bayonetta 3 | `01004A4010FEA000` | Released | 0.2.3 | - | - | Supported | - | fps, shaders | - |
| Bayonetta Origins: Cereza and the Lost Demon | `0100CF5010FEC000` | Released | 0.2.3 | - | 3 | Supported | - | shaders | Adreno 740 (turnip), Adreno 619 (turnip) |
| Big Brain Academy: Brain vs. Brain | `0100620012D6E000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Biomutant | `01004BA017CD6000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| BioShock Infinite: The Complete Edition | `0100D560102C8000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 750 (turnip), Adreno 750 (qualcomm) |
| Blasphemous | `0100698009C6E000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Blasphemous 2 | `010040801A4C8000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| BLAZBLUE CENTRALFICTION Special Edition | `0100EE800C93E000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Bloodstained: Curse of the Moon | `01004B800AF5A000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Bloodstained: Curse of the Moon 2 | `01004680124E6000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Bloodstained: Ritual of the Night | `0100BF500207C000` | Released | 0.2.3 | - | - | Untested | - | fps, shaders | - |
| Bluey: The Videogame | `01008C2019598000` | Released | 0.2.3 | - | - | Supported | - | shaders, prewarm | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Boomerang Fu | `010081A00EE62000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 750 (turnip) |
| Borderlands 3 Ultimate Edition | `01009970122E4000` | Released | 0.2.3 | - | - | Supported | - | fps, shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Borderlands: Game of the Year Edition | `010064800F66A000` | Released | 0.2.3 | - | 3 | Untested | - | shaders | - |
| Brain Memory Training Academy | `0100F5D01DA3A000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| BRAVELY DEFAULT II | `01006DC010326000` | Released | 0.2.3 | - | 2 | Supported | - | recommend, fps, shaders | Adreno 740 (turnip) |
| Broforce | `010060A00B53C000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (qualcomm), Adreno 740 (turnip) |
| Brotato | `01002EF01A316000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Burnout Paradise Remastered | `0100DBF01000A000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 735 (turnip) |
| Captain Toad: Treasure Tracker | `01009BF0072D4000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (turnip) |
| CAPTAIN TSUBASA 2: WORLD FIGHTERS | `01009720213B0000` | Released | 0.2.3 | - | - | Experimental | - | aspect, shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Captain Tsubasa: Rise of New Champions | `0100EAE010560000` | Released | 0.2.3 | - | - | Supported | - | fps, shaders | Adreno 825 (turnip), Adreno 740 (turnip), Xclipse 540 (radv) |
| Cardfight!! Vanguard Dear Days 2 | `0100B6F01DAF6000` | Released | 0.2.3 | - | - | Untested | patches | shaders | - |
| Castlevania: Belmont's Curse | `0100BA4026E94000` | Released | 0.2.3 | - | - | 1.1.0: Supported, 1.1.4: Untested | - | fps, aspect, shaders | Adreno 740 |
| Catherine: Full Body | `0100BF00112C0000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 830 (turnip) |
| Celeste | `01002B30028F6000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (turnip) |
| Chained Echoes | `0100C510166F0000` | Released | 0.2.3 | - | - | Experimental | - | aspect, shaders | Adreno 740 (turnip) |
| Circuit Superstars | `010001000EB0C000` | Released | 0.2.3 | - | 3 | Supported | - | shaders | Adreno 650 (turnip) |
| Citizen Sleeper | `0100A650179CA000` | Released | 0.2.3 | - | - | Supported | qcom-push-desc | recommend, shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Citizen Sleeper 2: Starward Vector | `0100B4001F81C000` | Released | 0.2.3 | - | - | Supported | - | recommend, shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| CloverPit | `0100ABA02501A000` | Released | 0.2.3 | - | - | Supported | - | recommend, shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Constance | `010030B01DC52000` | Released | 0.2.3 | - | 3 | Supported | - | fps, shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Contra: Operation Galuga | `0100CF401A98E000` | Released | 0.2.3 | - | 3 | Supported | - | fps, shaders | Adreno 830 (turnip) |
| Cozy Land | `0100777022394000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Crash Bandicoot 4: It's About Time | `010073401175E000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Crash Bandicoot N. Sane Trilogy | `0100D1B006744000` | Released | 0.2.3 | - | - | Supported | - | recommend, fps, shaders, prewarm | Adreno 730 (turnip), Adreno 740 (turnip) |
| Crash Team Racing Nitro-Fueled | `0100F9F00C696000` | Released | 0.2.3 | - | - | Supported | - | fps, aspect, shaders | Adreno 740 (turnip) |
| Cricket 24 | `010026501B4C6000` | Released | 0.2.3 | - | - | 1.0.0: Supported, 1.2.0: Untested | - | fps, shaders | Adreno 740 (turnip) |
| CRISIS CORE -FINAL FANTASY VII- REUNION | `01004BC0166CC000` | Released | 0.2.3 | - | - | Supported | - | options, shaders | Adreno 740 (turnip), Adreno 740 (qualcomm), Adreno 840 (turnip) |
| Cruis'n Blast | `0100B41013C82000` | Released | 0.2.3 | - | - | Supported | - | recommend, shaders | Adreno 740 (turnip) |
| Cult of the Lamb | `01002E7016C46000` | Released | 0.2.3 | - | 2 | Supported | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Cuphead | `0100A5C00D162000` | Released | 0.2.3 | - | - | Verified | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Cytus α | `010063100B2C2000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| DAEMON X MACHINA | `0100B6400CA56000` | Released | 0.2.3 | - | - | Untested | patches | fps, shaders | - |
| Dark Auction | `010029A0250DE000` | Released | 0.2.3 | - | 3 | Supported | patches | fps, shaders | Adreno 740 (turnip) |
| DARK SOULS: REMASTERED | `01004AB00A260000` | Released | 0.2.3 | - | - | Supported | patches | fps, shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Darkest Dungeon II | `0100E5E01C098000` | Released | 0.2.3 | - | - | 1.0.9: Supported, 1.1.0: Verified | - | fps, shaders | Adreno 830 (turnip), Adreno 740 (turnip), Adreno 740 (qualcomm), Adreno 650 (turnip) |
| DAVE THE DIVER | `010097F018538000` | Released | 0.2.3 | - | - | Experimental | - | fps, aspect, shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Dead Cells | `0100646009FBE000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 650 (turnip), Adreno 740 (qualcomm), Adreno 740 (turnip) |
| DEAD OR ALIVE Xtreme 3 Scarlet | `01009CC00C97C000` | Released | 0.2.3 | - | - | Supported | patches | shaders | Adreno 829 (qualcomm), Adreno 829 (turnip) |
| Demon Slayer -Kimetsu no Yaiba- The Hinokami Chronicles 2 | `0100AD80208A8000` | Released | 0.2.3 | - | - | Experimental | - | fps, aspect, shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Depixtion | `0100C9100FAE2000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Destroy All Humans! | `01009E701356A000` | Released | 0.2.3 | - | 2 | 1.0.0: Untested, 1.0.1: Supported | - | shaders | Adreno 750 (turnip) |
| Devil May Cry 3 Special Edition | `01007B600D5BC000` | Released | 0.2.3 | - | - | 1.0.0: Untested, 1.0.1: Supported | - | recommend, fps, shaders | Adreno 619 (turnip) |
| Diablo III: Eternal Collection | `01001B300B9BE000` | Released | 0.2.3 | - | - | Supported | - | aspect, shaders | Adreno 740 (turnip) |
| Digimon Story Cyber Sleuth: Complete Edition | `010014E00DB56000` | Released | 0.2.3 | - | - | Broken | - | shaders | Adreno 740 (turnip) |
| Digimon Story Time Stranger | `010062E01FE0C000` | Released | 0.2.3 | - | - | Supported | patches | fps, shaders, prewarm | Adreno 740 (qualcomm), Adreno 740 (turnip) |
| Disco Elysium - The Final Cut | `01006C5015E84000` | Released | 0.2.3 | - | - | Supported | - | fps, shaders | Adreno 830 (turnip), Adreno 830 (qualcomm), Adreno 740 (turnip) |
| Disgaea 4 Complete+ | `0100A9800E9B4000` | Released | 0.2.3 | - | 3 | Supported | - | shaders | Adreno 650 (turnip) |
| Disney Dreamlight Valley | `0100D39012C1A000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (turnip) |
| Disney Epic Mickey: Rebrushed | `0100DA201EBF8000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Dispatch | `01008BA02525A000` | Released | 0.2.3 | - | - | Supported | - | recommend, shaders | Adreno 750 (turnip), Adreno 750 (qualcomm) |
| Dog Man: Mission Impawsible | `0100D90020486000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Dome Keeper | `0100316025376000` | Released | 0.2.3 | - | - | Supported | - | recommend, shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Donkey Kong Country Returns HD | `01009D901BC56000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (turnip) |
| Donkey Kong Country: Tropical Freeze | `0100C1F0051B6000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| DOOM 3 | `010029D00E740000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| DOOM Eternal | `0100B1A00D8CE000` | Released | 0.2.3 | - | 2 | Supported | patches | options, recommend, fps, shaders | Adreno 740 (turnip), Adreno 740 (qualcomm), Adreno 732 (turnip), Adreno 840 (turnip), Adreno 830 (turnip) |
| Doraemon Story of Seasons | `010073700E412000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Doraemon Story of Seasons - Friends of the Great Kingdom | `01009B50139A8000` | Released | 0.2.3 | - | - | Supported | - | fps, shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Double Dragon Revive | `01006AE02236C000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| DRAGON BALL FighterZ | `0100A250097F0000` | Released | 0.2.3 | - | - | Supported | patches | aspect, shaders | Adreno 825 (turnip) |
| DRAGON BALL Z: KAKAROT + A NEW POWER AWAKENS SET | `010051C0134F8000` | Released | 0.2.3 | - | - | Experimental | - | fps, shaders | Adreno 740 (turnip) |
| DRAGON BALL: Sparking! ZERO | `010035F022078000` | Released | 0.2.3 | - | - | Supported | patches | fps, shaders | Adreno 825 (turnip), Adreno 825 (qualcomm), Adreno 740 (turnip), Adreno 740 (qualcomm), Adreno 644 (turnip) |
| DRAGON QUEST BUILDERS 2 | `010042000A986000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| DRAGON QUEST I & II HD-2D Remake | `0100D7C01F254000` | Released | 0.2.3 | - | - | Supported | - | fps, shaders | Adreno 740 (turnip), Adreno 740 (qualcomm), Adreno 750 (turnip) |
| DRAGON QUEST III HD-2D Remake | `01003E601E324000` | Released | 0.2.3 | - | - | Supported | - | fps, aspect, shaders | Adreno 740 (turnip) |
| Dragon Quest Monsters: The Dark Prince | `0100A77018EA0000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| DRAGON QUEST MONSTERS: The Withered World | `01000F1021FB0000` | Released | 0.2.3 | - | - | Supported | - | fps, shaders | Adreno 740 (turnip) |
| DRAGON QUEST VII Reimagined | `0100A9D01C446000` | Released | 0.2.3 | - | - | 1.0.0: Untested, 1.1.0: Untested, 1.2.0: Supported | - | fps, shaders | Adreno 750 (turnip), Adreno 840 (turnip) |
| DRAGON QUEST VII Reimagined (Asian version) | `0100505021440000` | Released | 0.2.3 | - | - | Untested | - | recommend, shaders | - |
| DRAGON QUEST XI S: Echoes of an Elusive Age - Definitive Edition | `01006C300E9F0000` | Released | 0.2.3 | - | - | 1.0.3: Untested, 1.0.4: Supported | - | fps, shaders | Adreno 740 (turnip) |
| Dragon's Dogma: Dark Arisen | `010032C00AC58000` | Released | 0.2.3 | - | - | Untested | - | fps, shaders | - |
| Dreadout | `01000B202041A000` | Released | 0.2.3 | - | 3 | Verified | - | shaders | Adreno 740 (qualcomm), Adreno 740 (turnip) |
| Dreadout 2 | `010032B01C6F2000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Dying Light Platinum Edition | `01008C8012920000` | Released | 0.2.3 | - | - | Experimental | - | fps, shaders | Adreno 830 (turnip) |
| EA SPORTS FC 27 | `0100C49025D3E000` | Released | 0.2.3 | - | - | 1.8d.6523: Supported, 1.8d.f570: Untested, 1.8f.2caf: Verified | - | fps, aspect, shaders, prewarm | Adreno 740 (turnip), Adreno 740 (qualcomm), Adreno 650 (turnip) |
| Emio - The Smiling Man: Famicom Detective Club | `0100A9501759E000` | Released | 0.2.3 | - | - | Supported | - | shaders | - |
| ENDER LILIES: Quietus of the Knights | `0100CCF012E9A000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Europa | `0100C8E01DD16000` | Released | 0.2.3 | - | - | Supported | - | recommend, fps, shaders | Adreno 740 (turnip) |
| FANTASIAN Neo Dimension | `01001BB01E8E2000` | Released | 0.2.3 | - | - | 1.0.0: Untested, 1.0.2: Supported | - | shaders | Adreno 740 (turnip) |
| FANTASY LIFE i: The Girl Who Steals Time | `0100755017EE0000` | Released | 0.2.3 | - | - | 1.5.0: Experimental, 2.2.0: Supported | - | fps, shaders | Adreno 740 (turnip), Adreno 825 (turnip) |
| Farming Simulator 26: Nintendo Switch Edition | `0100D440269E8000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Fate/hollow ataraxia REMASTERED | `010070E022546000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Fate/Samurai Remnant | `01003AE01AA76000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| FIFA 18 | `0100F7B002340000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| FIFA 23 Legacy Edition | `01001C8016B4E000` | Coming | 0.3.0 | - | 4 | Supported | - | shaders | Adreno 650 (turnip) |
| FINAL FANTASY (Pixel Remaster) | `01000EA014150000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| FINAL FANTASY CRYSTAL CHRONICLES Remastered Edition | `0100CE4010AAC000` | Released | 0.2.3 | - | - | Untested | patches | shaders | - |
| FINAL FANTASY RESONANCE | `0100606026F12000` | Released | 0.2.3 | - | - | Supported | - | fps, aspect, shaders, prewarm | Adreno 650 (turnip) |
| FINAL FANTASY RESONANCE (Asian release) | `0100B8A026F14000` | Released | 0.2.3 | - | - | Supported | - | fps, shaders | Adreno 830 (turnip), Adreno 830 (qualcomm) |
| FINAL FANTASY TACTICS - The Ivalice Chronicles | `010038B015560000` | Released | 0.2.3 | - | 1 | 1.2.0: Untested, 1.4.0: Untested, 1.5.0: Experimental | patches, extra-py | shaders | Adreno 740 (turnip) |
| FINAL FANTASY V | `0100AA201415C000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| FINAL FANTASY VI (Pixel Remaster) | `0100AA001415E000` | Released | 0.2.3 | - | - | Untested | - | cheats, shaders | - |
| FINAL FANTASY VIII Remastered | `01008B900DC0A000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| FINAL FANTASY X/X-2 HD Remaster | `0100BC300CB48000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (qualcomm), Adreno 740 (turnip) |
| FINAL FANTASY XII THE ZODIAC AGE | `0100EB100AB42000` | Released | 0.2.3 | - | - | Experimental | - | shaders | Adreno 740 (turnip) |
| Fire Emblem Engage | `0100A6301214E000` | Released | 0.2.3 | - | - | Supported | patches | options, recommend, fps, shaders | Adreno 740 (turnip), Adreno 840 (qualcomm), Adreno 840 (turnip) |
| Fire Emblem: Three Houses | `010055D009F78000` | Released | 0.2.3 | - | - | Experimental | patches | fps, aspect, shaders | Adreno 740 (qualcomm), Adreno 740 (turnip) |
| Five Nights at Freddy's: Help Wanted 2 | `010032F01F7CC000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Five Nights at Freddy's: Into the Pit | `010015F01C8EC000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Five Nights at Freddy's: Security Breach | `01009060193C4000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Football Manager 26 Touch | `0100D4A023450000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Gabby's Dollhouse: Ready to Party | `0100F69020BD8000` | Released | 0.2.3 | - | 3 | Supported | - | shaders | Adreno 740 (turnip) |
| Ghost Trick: Phantom Detective | `010029B018432000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| GOD EATER 3 | `01001C700873E000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Godzilla: Destroy All Monsters Melee Remastered | `0100A00026D70000` | Released | 0.2.3 | - | 3 | Supported | - | recommend, shaders | Adreno 740 (turnip) |
| Golf Story | `0100779004172000` | Released | 0.2.3 | - | 3 | Supported | - | shaders | Adreno 740 (turnip) |
| Good Job! | `0100B0500FE4E000` | Released | 0.2.3 | - | 1 | Supported | - | recommend, fps, shaders | Adreno 740 (turnip) |
| Grand Theft Auto: Vice City - The Definitive Edition | `0100182014022000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Graveyard Keeper | `0100B6800B5C8000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Graveyard Keeper 2 | `0100005027A18000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| GrimGrimoire OnceMore | `0100189018E56000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (qualcomm), Adreno 740 (turnip) |
| GRIS | `0100E1700C31C000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (turnip) |
| Guilty Gear -Strive- | `0100AB401F136000` | Released | 0.2.3 | - | 1 | Supported | - | shaders | Adreno 650 (qualcomm), Adreno 829 (turnip), Adreno 829 (qualcomm), Adreno 650 (turnip) |
| Hades | `0100535012974000` | Released | 0.3.0 | kit.guest_vulkan | - | Supported | guest-vulkan | fps, shaders | Adreno 740 (turnip), Adreno 825 (turnip), Adreno 735 (turnip) |
| Hades II | `0100A00019DE0000` | Released | 0.2.3 | - | - | 0.0.126424: Untested, 1.0.141667: Supported | - | fps, shaders, prewarm | Adreno 740 (turnip) |
| HARVESTELLA | `0100521017B2A000` | Released | 0.2.3 | - | - | Untested | - | options, recommend, shaders | - |
| Hatsune Miku Logic Paint S | `0100B4101459A000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Hellblade: Senua's Sacrifice | `010044500CF8E000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| High On Life | `0100C1101EE5A000` | Released | 0.2.3 | - | 2 | Supported | - | shaders | - |
| Hogwarts Legacy | `0100F7E00C70E000` | Released | 0.2.3 | - | - | 1.0.5: Supported, 1.0.0: Untested | - | fps, local-play, shaders, prewarm | Adreno 740 (turnip), Adreno 750 (turnip), Adreno 740 (qualcomm) |
| Hollow Knight | `0100633007D48000` | Released | 0.2.3 | - | - | Supported | - | fps, shaders | Adreno 650 (turnip), Adreno 740 (qualcomm), Adreno 740 (turnip) |
| Hollow Knight: Silksong | `010013C00E930000` | Released | 0.2.3 | - | - | 1.0.30000: Supported, 1.0.30000b: Experimental, 1.1.33182: Supported, 1.1.33404: Supported | - | fps, shaders | Adreno 650 (turnip), Adreno 740 (qualcomm), Adreno 740 (turnip) |
| HOT WHEELS UNLEASHED 2 - Turbocharged | `01001BE01908C000` | Released | 0.2.3 | - | - | Supported | qcom-push-desc | recommend, fps, shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Hotline Miami | `0100D0E00E51E001` | Released | 0.2.3 | - | 1 | Supported | - | shaders | Adreno 740 (qualcomm), Adreno 740 (turnip) |
| Hotline Miami 2: Wrong Number | `0100D0E00E51E002` | Released | 0.2.3 | - | 1 | Supported | - | shaders | Adreno 740 (qualcomm), Adreno 740 (turnip) |
| Hyrule Warriors: Age of Calamity | `01002B00111A2000` | Released | 0.2.3 | - | - | Supported | patches | fps, shaders, prewarm | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Hyrule Warriors: Definitive Edition | `0100AE00096EA000` | Released | 0.2.3 | - | - | Supported | extra-py | fps, shaders | Adreno 740 (turnip), Adreno 740 (qualcomm), Adreno 830 (turnip) |
| Iconoclasts | `0100BC60099FE000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| INAZUMA ELEVEN: Victory Road | `0100B36008F90000` | Released | 0.2.3 | - | 1 | Experimental | - | fps, shaders | Adreno 740 (turnip) |
| Inscryption | `010027F017B12000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (qualcomm), Adreno 740 (turnip) |
| INSIDE | `0100D2D009028000` | Released | 0.2.3 | - | - | 1.0.0: Untested, 1.0.3: Supported | - | shaders | Adreno 720 (qualcomm), Adreno 720 (turnip) |
| Iron Meat | `0100367012A7E000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (turnip) |
| Is This Seat Taken? | `0100B1F023E08000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| It Takes Two | `010092A0172E4000` | Released | 0.2.3 | - | 3 | Supported | - | fps, shaders | Adreno 830 (turnip) |
| Japanese Rural Life Adventure | `0100ECB027316000` | Released | 0.2.3 | - | 1 | Supported | - | fps, shaders | Adreno 830 (qualcomm), Adreno 830 (turnip) |
| K-Pop Rising - Dream to Shine | `0100C9302832C000` | Released | 0.2.3 | - | - | Supported | - | recommend, fps, shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Katamari Damacy REROLL | `0100D7000C2C6000` | Released | 0.2.3 | - | - | Supported | patches | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| KEMONO FRIENDS PICROSS | `01004B100BDA2000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Kingdom Hearts Birth by Sleep Final Mix | `010090C022978004` | Released | 0.3.0 | kit.guest_vulkan | - | Supported | - | - | Adreno 750 (qualcomm) |
| Kingdom Hearts Final Mix | `010090C022978001` | Released | 0.3.0 | kit.guest_vulkan | - | Supported | - | - | Adreno 740 (qualcomm), Adreno 740 (turnip) |
| Kingdom Hearts II Final Mix | `010090C022978003` | Released | 0.3.0 | kit.guest_vulkan | - | Supported | - | - | Adreno 740 (qualcomm), Adreno 740 (turnip) |
| Kingdom Two Crowns | `01005EF003FF2000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Kingdom: New Lands | `0100BD9004AB6000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Kirby and the Forgotten Land | `01004D300C5AE000` | Released | 0.2.3 | - | - | Supported | - | fps, aspect, shaders | Adreno 740 (turnip) |
| Kirby Star Allies | `01007E3006DDA000` | Released | 0.2.3 | - | - | Supported | - | fps, shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Kirby's Dream Buffet | `0100A8E016236000` | Released | 0.2.3 | - | 3 | Supported | - | shaders | Adreno 650 (turnip) |
| Kirby's Return to Dream Land Deluxe | `01006B601380E000` | Released | 0.2.3 | - | - | Supported | firmware-fonts | aspect, shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Kubits Gallery | `0100D5701E874000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Kynseed | `0100783020A1A000` | Released | 0.2.3 | - | 3 | Supported | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| L.A. Noire | `0100830004FB6000` | Released | 0.2.3 | - | - | Broken | - | shaders | Adreno 740 (turnip) |
| LEGO 2K Drive | `0100739018020000` | Released | 0.2.3 | - | - | Experimental | - | fps, shaders | Adreno 740 (turnip) |
| LEGO Bricktales | `0100B12017F0A000` | Released | 0.2.3 | - | 3 | Experimental | - | shaders | Adreno 740 (turnip) |
| LEGO CITY UNDERCOVER | `010085500130A000` | Released | 0.2.3 | - | - | Experimental | - | shaders | Adreno 740 (turnip) |
| LEGO MARVEL Super Heroes | `01006F600FFC8000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Library Of Ruina | `0100E7A019246000` | Released | 0.2.3 | - | - | Untested | patches | shaders | - |
| Life is Strange Remastered | `0100DC301186A000` | Released | 0.2.3 | - | - | Supported | - | fps, shaders | Adreno 825 (turnip) |
| Little Nightmares II | `010097100EDD6000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Little Nightmares III | `010066101A55A000` | Released | 0.2.3 | - | - | Untested | - | fps, shaders | - |
| LIVE A LIVE | `0100C29017106000` | Released | 0.2.3 | - | - | Supported | - | fps, shaders | Adreno 750 (turnip) |
| Live A Live | `0100CF801776C000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Logic Pic | `0100ADE018E72000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| LOLLIPOP CHAINSAW RePOP | `0100DD301A686000` | Released | 0.2.3 | - | - | Supported | - | fps, shaders | Adreno 825 (turnip) |
| Lonely Mountains: Downhill | `0100A0C00E0DE000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Luigi's Mansion 3 | `0100DCA0064A6000` | Released | 0.2.3 | - | - | Supported | - | options, recommend, fps, aspect, shaders, prewarm | Adreno 740 (turnip), Mali-G615 (panvk) |
| Magical Girl Witch Trials | `01006C5027060000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Mario & Luigi: Brothership | `01006D0017F7A000` | Released | 0.2.3 | - | - | Supported | - | recommend, fps, shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Mario + Rabbids Kingdom Battle | `010067300059A000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Mario + Rabbids® Sparks of Hope | `0100317013770000` | Released | 0.2.3 | - | - | Verified | - | shaders | Adreno 810 (turnip), Adreno 740 (turnip) |
| Mario Kart 8 Deluxe | `0100152000022000` | Released | 0.2.3 | - | - | 4.0.0: Untested, 4.0.1: Supported | patches | aspect, local-play, online-play, shaders | Adreno 740 (turnip) |
| Mario Party Superstars | `01006FE013472000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (turnip) |
| Mario Tennis Aces | `0100BDE00862A000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Mario vs. Donkey Kong | `0100B99019412000` | Released | 0.2.3 | - | - | Supported | patches | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm), Adreno 722 (turnip) |
| Marvel Ultimate Alliance 3: The Black Order | `010060700AC50000` | Released | 0.2.3 | - | 2 | Verified | - | recommend, fps, shaders | Adreno 740 (qualcomm), Adreno 740 (turnip), Adreno 825 (turnip) |
| Master Detective Archives: RAIN CODE | `0100149019460000` | Released | 0.2.3 | - | - | Experimental | - | recommend, fps, shaders | Adreno 740 (turnip) |
| Mega Man 11 | `0100B0C0086B0000` | Released | 0.2.3 | - | - | Supported | - | fps, shaders | Adreno 740 (turnip) |
| Mega Man Legacy Collection | `01002D4007AE0000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Mega Man Star Force Legacy Collection | `0100C99024EDE000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| MEGAMAN BATTLE NETWORK LEGACY COLLECTION Vol.1 | `010038E016264000` | Released | 0.2.3 | - | - | Untested | - | recommend, shaders | - |
| MEGAMAN BATTLE NETWORK LEGACY COLLECTION Vol.2 | `0100734016266000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Melatonin | `010012301932A000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 650 (turnip), Adreno 650 (qualcomm) |
| MELTY BLOOD: TYPE LUMINA | `01001E30126A0000` | Coming | 0.3.0 | friends.play-history-key | - | Supported | - | shaders, prewarm | Adreno 840 (turnip) |
| Metro 2033 Redux | `0100D4900E82C000` | Released | 0.2.3 | - | 3 | Untested | - | shaders | - |
| Metroid Dread | `010093801237C000` | Released | 0.2.3 | - | - | 2.1.0: Supported, 1.0.0: Experimental | patches | fps, aspect, shaders | Adreno 740 (turnip), Adreno 830 (turnip), Adreno 830 (qualcomm) |
| Metroid Prime 4: Beyond | `010019A01E2F2000` | Released | 0.2.3 | - | - | Experimental | patches | recommend, shaders | - |
| Metroid Prime Remastered | `010012101468C000` | Released | 0.2.3 | - | - | Supported | - | recommend, shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Mighty Morphin Power Rangers: Rita's Rewind | `0100CAC01C2E4000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Mina the Hollower | `0100DCD01F306000` | Released | 0.2.3 | - | - | Experimental | - | fps, shaders | Adreno 740 (turnip) |
| Minecraft Dungeons | `01006C100EC08000` | Released | 0.2.3 | - | 3 | Verified | - | fps, shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Minecraft Dungeons II | `0100A7C01B792000` | Released | 0.2.3 | - | - | Supported | - | fps, shaders | Adreno 740 (turnip) |
| Minecraft: Story Mode - Season Two | `01003EF007ABA000` | Released | 0.2.3 | - | 3 | Supported | - | shaders | Adreno 740 (turnip) |
| Monster Hunter Rise | `0100B04011742000` | Released | 0.2.3 | - | - | Supported | - | fps, shaders | Adreno 740 (qualcomm), Adreno 740 (turnip), Adreno 825, Adreno 650 (turnip) |
| Monster Hunter Stories 2: Wings of Ruin | `0100E21011446000` | Released | 0.2.3 | - | 1 | 1.5.2: Untested, 1.6.1: Supported | - | fps, shaders | Adreno 740 (turnip) |
| Monster Sanctuary | `0100A0F00DA68000` | Released | 0.2.3 | - | - | Experimental | - | aspect, shaders | Adreno 740 |
| Monster Train 2 | `010051701FB46000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Moomin: Midsummer Madness | `010009E0263CA000` | Released | 0.2.3 | - | - | Verified | - | shaders | Adreno 740 (turnip) |
| Mortal Kombat 1 | `01006560184E6000` | Released | 0.2.3 | - | - | Untested | - | options, recommend, shaders | - |
| Mortal Kombat 11 | `0100F2200C984000` | Released | 0.2.3 | - | - | Untested | patches | options, recommend, shaders | - |
| MotoGP 25 | `01006C7021024000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (turnip) |
| Moving Out | `0100C4C00E73E000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (turnip) |
| Muse Dash | `01008E200C5C2000` | Coming | 0.3.0 | - | 4 | Supported | - | shaders | Adreno 650 (turnip) |
| My Nonogram Waifu: Forbidden Love | `010019801C616000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| My Time at Sandrock | `0100B63016916000` | Released | 0.2.3 | - | - | Supported | - | fps, aspect, shaders | - |
| NARUTO X BORUTO Ultimate Ninja STORM CONNECTIONS | `01005A20190A6000` | Released | 0.2.3 | - | - | Supported | - | fps, shaders | Adreno 740 (turnip), Adreno 740 (qualcomm), Adreno 710 (turnip) |
| NARUTO X BORUTO Ultimate Ninja STORM CONNECTIONS | `0100D2D0190A4000` | Released | 0.2.3 | - | - | Experimental | - | fps, shaders | Adreno 740 (turnip) |
| NBA 2K26 | `0100CBF022E18000` | Released | 0.2.3 | - | - | 1.03: Supported, 1.10: Untested | - | options, recommend, fps, shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Need For Speed™ Hot Pursuit Remastered | `010029B0118E8000` | Released | 0.2.3 | - | - | Verified | patches | fps, shaders | Adreno 735 (qualcomm), Adreno 735 (turnip) |
| NEO: The World Ends with You | `010043B013C5C000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (qualcomm), Adreno 740 (turnip) |
| Neva | `01001D301B83A000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (turnip) |
| New Pokemon Snap | `0100F4300BF2C000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (turnip) |
| Ni no Kuni II: Revenant Kingdom | `0100BE7013E06000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 735 (turnip), Adreno 840 (turnip) |
| NieR:Automata The End of YoRHa Edition | `010056B015FE8000` | Released | 0.2.3 | - | - | 1.0.3: Untested, 1.0.2: Supported | patches | fps, shaders | Adreno 740 (turnip) |
| NieR:Automata The End of YoRHa Edition | `0100B8E016F76000` | Released | 0.2.3 | - | - | Supported | patches | fps, shaders, prewarm | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Nine Sols | `0100D810170D0000` | Released | 0.2.3 | - | - | Supported | - | recommend, shaders | Adreno 825 (turnip) |
| NINJA GAIDEN: Ragebound | `0100781020710000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (turnip) |
| No Man's Sky | `0100853015E86000` | Released | 0.2.3 | - | - | Untested | - | options, shaders | - |
| No More Heroes 3 | `01007C600EB42000` | Released | 0.2.3 | - | - | Experimental | - | recommend, fps, shaders | Adreno 740 (turnip) |
| NOBUNAGA'S AMBITION: Awakening (Asian version) | `01007AB012872000` | Released | 0.2.3 | - | - | Untested | - | recommend, shaders | - |
| NONO ADVENTURE | `0100DC201AB0C000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Nonogram Minimal | `0100530012364000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Nonograms Prophecy | `0100FF500E738000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| OCTOPATH TRAVELER | `010057D006492000` | Released | 0.2.3 | - | - | Supported | patches | fps, shaders | Adreno 740 (turnip), Adreno 740 (qualcomm), Adreno 750 (turnip), Adreno 750 (qualcomm) |
| OCTOPATH TRAVELER 0 | `01005270232F2000` | Released | 0.2.3 | - | - | 1.0.5: Experimental, 1.0.6: Untested | - | fps, aspect, shaders, prewarm | - |
| OCTOPATH TRAVELER 0 (Asian version) | `01001300232F4000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| OCTOPATH TRAVELER II | `0100A3501946E000` | Released | 0.2.3 | - | - | Supported | - | fps, shaders | Adreno 740 (qualcomm), Adreno 740 (turnip) |
| Once Upon a Katamari | `0100BDF0197C8000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| One Piece Odyssey Deluxe Edition | `0100D9601A994000` | Released | 0.2.3 | - | - | Experimental | - | fps, shaders | Adreno 740 (turnip) |
| One Piece Pirate Warriors 4 | `01008FE00E2F6000` | Released | 0.2.3 | - | - | Supported | - | fps, shaders | Adreno 735 (turnip), Adreno 710 (turnip) |
| Ori and the Blind Forest: Definitive Edition | `010061D00DB74000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 750 (qualcomm), Adreno 750 (turnip) |
| Ori and the Will of the Wisps | `01008DD013200000` | Released | 0.2.3 | - | - | Supported | patches | fps, shaders | Adreno 740 (turnip), Adreno 750 (turnip), Adreno 750 (qualcomm) |
| Outer Wilds | `01003DC0144B6000` | Released | 0.2.3 | - | - | Supported | - | recommend, fps, shaders | Adreno 735 (turnip), Adreno 735 (qualcomm), Adreno 830 (turnip), Adreno 830 (qualcomm) |
| Outlast 2 | `0100DE70085E8000` | Released | 0.2.3 | - | - | Untested | patches | fps, aspect, shaders | - |
| Outlast: Bundle of Terror | `01008D4007A1E000` | Released | 0.2.3 | - | - | Untested | patches | options, shaders | - |
| Overcooked! All You Can Eat | `0100F28011892000` | Released | 0.2.3 | - | 3 | Supported | - | shaders | Adreno 740 (turnip) |
| Paper Mario: The Origami King | `0100A3900C3E2000` | Released | 0.2.3 | - | - | Supported | patches | fps, shaders | Adreno 740 (turnip), Adreno 740 (qualcomm), Adreno 730 (turnip) |
| Paper Mario: The Thousand-Year Door | `0100ECD018EBE000` | Released | 0.2.3 | - | - | Supported | patches | fps, shaders | Adreno 740 (turnip), Adreno 740 (qualcomm), Adreno 730 (turnip) |
| Patrick's Parabox | `0100E44016C22000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| PAW Patrol Dino World | `010091B022A8A000` | Released | 0.2.3 | - | 3 | Supported | - | recommend, fps, shaders | Adreno 740 (turnip) |
| PAW Patrol World | `0100273018D70000` | Released | 0.2.3 | - | 3 | Supported | - | fps, shaders | Adreno 740 (turnip) |
| Pepper Grinder | `0100B98019068000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (qualcomm), Adreno 740 (turnip) |
| Persona 3 Portable | `0100DCD01525A000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Persona 4 Golden | `010062B01525C000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 750 (qualcomm), Adreno 750 (turnip) |
| Persona 5 Royal | `01005CA01580E000` | Released | 0.2.3 | - | - | Supported | - | fps, aspect, shaders | Adreno 740 (turnip) |
| Persona 5 Royal (Asia) | `01004B10157F2000` | Released | 0.2.3 | - | 1 | Experimental | - | fps, aspect, shaders | Adreno 750 (turnip), Adreno 829 (qualcomm), Adreno 829 (turnip) |
| Persona 5 Strikers | `0100801011C3E000` | Released | 0.2.3 | - | - | Supported | - | fps, shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Persona 5 Tactica | `010087701B092000` | Released | 0.2.3 | - | - | Supported | - | fps, shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Phoenix Wright: Ace Attorney Trilogy | `0100CB000A142000` | Released | 0.2.3 | - | 3 | Untested | - | shaders | - |
| Phoenotopia: Awakening | `01005E100A4F0000` | Released | 0.2.3 | - | 3 | Supported | - | shaders | Adreno 650 (turnip) |
| Pic-a-Pix Deluxe | `01005F900416E000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Pic-a-Pix Pieces | `010065500C980000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Picross -LogiartGrimoire- | `010061501E5C4000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| PICROSS LORD OF THE NAZARICK | `010012100E8DC000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| PICROSS Records of The Shield Hero | `01004C602018A000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Picross S | `0100BA0003EEA000` | Released | 0.2.3 | - | 3 | Supported | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| PICROSS S CAPCOM CLASSICS edition | `01009AD023F90000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| PICROSS S Doraemon & F Characters edition | `01002B901FA74000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Picross S GENESIS & Master System edition | `010089701567A000` | Released | 0.2.3 | - | 3 | Supported | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| PICROSS S NAMCO LEGENDARY edition | `010015101DEF8000` | Released | 0.2.3 | - | 2 | Supported | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| PICROSS S SNK CLASSICS & NEOGEO edition | `0100122023706000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Picross S2 | `0100C9600A88E000` | Released | 0.2.3 | - | 3 | Supported | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Picross S3 | `010079200D330000` | Released | 0.2.3 | - | 3 | Supported | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Picross S4 | `0100C250115DC000` | Released | 0.2.3 | - | 3 | Supported | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Picross S5 | `0100AC30133EC000` | Released | 0.2.3 | - | 3 | Supported | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Picross S6 | `010025901432A000` | Released | 0.2.3 | - | 3 | Supported | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Picross S7 | `01009B2016104000` | Released | 0.2.3 | - | 3 | Supported | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Picross S8 | `01002CE017D26000` | Released | 0.2.3 | - | 3 | Supported | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Picross S9 | `010021A0197BA000` | Released | 0.2.3 | - | 3 | Supported | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Picross S＋ | `0100D7B01AE58000` | Released | 0.2.3 | - | 2 | Supported | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| PICROSS X : PICBITS VS UZBOROSS | `0100F08018840000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Picross™ : Juufuutei Raden™'s Guide for Pixel Museum | `01003D2020ABA000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Pictooi | `0100C8B0153CE000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| PictoQuest | `010043B00E1CE000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Picture Painting Puzzle 1000! | `0100A1A00C5D8000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Piczle Colors | `010029600CD44000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Piczle Cross Adventure | `01000EE010B40000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Piczle Cross: Rune Factory | `0100147020984000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Piczle Cross: Story of Seasons | `01003F201C5BA000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Piczle Lines 2: Into The Puzzleverse | `01008B1019442000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Piczle Lines DX | `01006960121A8001` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Piczle Lines DX 500 More Puzzles! | `01006960121A8002` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Piczle Puzzle & Watch Collection | `01001A30155B6000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Pikmin 4 | `0100B7C00933A000` | Released | 0.2.3 | - | - | 1.1.1: Untested, 2.0.0: Supported | patches | recommend, fps, shaders | Adreno 722 (turnip), Adreno 722 (qualcomm), Adreno 740 (turnip) |
| Pixel Puzzle Makeout League | `010000E00E612000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Planet of Lana | `01003AD01D316000` | Released | 0.2.3 | - | 1 | Untested | - | shaders | - |
| Planet of Lana II | `010015401F89E000` | Released | 0.2.3 | - | 1 | Untested | - | fps, shaders | - |
| Pokémon Brilliant Diamond | `0100000011D90000` | Released | 0.2.3 | - | - | Supported | - | fps, aspect, shaders | Adreno 810 (turnip) |
| Pokémon Legends: Arceus | `01001F5010DFA000` | Released | 0.2.3 | - | - | Supported | - | fps, aspect, shaders, prewarm | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Pokémon Legends: Z-A | `0100F43008C44000` | Released | 0.2.3 | - | - | Supported | patches | recommend, fps, shaders, prewarm | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Pokémon Mystery Dungeon: Rescue Team DX | `01003D200BAA2000` | Released | 0.2.3 | - | - | Supported | patches | shaders | Adreno 740 (qualcomm), Adreno 740 (turnip) |
| Pokémon Scarlet | `0100A3D008C5C000` | Released | 0.2.3 | - | - | 1.0.0: Untested, 4.0.0: Experimental | - | fps, shaders, prewarm | Adreno 740 (turnip), Adreno 740 |
| Pokémon Shield | `01008DB008C2C000` | Released | 0.2.3 | - | - | Supported | patches | fps, aspect, shaders, prewarm | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Pokémon Shining Pearl | `010018E011D92000` | Released | 0.2.3 | - | - | Experimental | - | fps, aspect, shaders, prewarm | Adreno 740 (turnip) |
| Pokémon Sword | `0100ABF008968000` | Released | 0.2.3 | - | - | Supported | patches | fps, aspect, shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Pokémon Violet | `01008F6008C5E000` | Released | 0.2.3 | - | - | 1.0.0: Untested, 4.0.0: Experimental | - | fps, shaders | Adreno 740 (turnip) |
| Pokémon: Let's Go, Eevee! | `0100187003A36000` | Released | 0.2.3 | - | - | Experimental | - | shaders | Adreno 740 (turnip) |
| Pokémon: Let's Go, Pikachu! | `010003F003A34000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Portal | `01007BB017812000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Portal 2 | `0100ABD01785C000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Prince of Persia: The Lost Crown | `0100210019428000` | Released | 0.2.3 | - | 2 | Supported | - | shaders | Adreno 740 (turnip) |
| Princess Peach: Showtime! | `01007A3009184000` | Released | 0.2.3 | - | 3 | Verified | - | shaders | Adreno 740 (turnip) |
| Professor Layton and the New World of Steam | `01007E301AA90000` | Released | 0.2.3 | - | - | Experimental | - | fps, shaders | Adreno 740 (turnip) |
| Pummel Party | `01007BA01B9B2000` | Released | 0.2.3 | - | - | Supported | - | fps, shaders | Adreno 830 (turnip) |
| Puppy Cross | `0100A2B013C4E000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Puyo Puyo Tetris 2 | `010038E011940000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (qualcomm), Adreno 740 (turnip) |
| Raging Loop | `010020400E1C2000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Rayman Legends: Definitive Edition | `01005FF002E2A000` | Released | 0.2.3 | - | - | Broken | - | shaders | Adreno 825 (turnip) |
| Red Dead Redemption | `01007820196A6000` | Released | 0.2.3 | - | - | Supported | qcom-push-desc | fps, shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Refunct | `01007A800D520000` | Released | 0.2.3 | - | - | Untested | - | recommend, shaders | - |
| Resident Evil | `010050F00BC1A000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (turnip) |
| Resident Evil 4 | `010099A00BC1E000` | Released | 0.2.3 | - | - | Experimental | - | aspect, shaders, prewarm | Adreno 740 (turnip) |
| Resident Evil 5 | `010018100CD46000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Resident Evil 6 | `01002A000CD48000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Resident Evil Revelations | `0100643002136000` | Coming | 0.3.0 | rewriter.jump-masked-tbnz | - | Supported | - | fps, shaders | Adreno 830 (turnip) |
| Return of the Obra Dinn | `010032E00E6E2000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Rhythm Heaven Groove | `0100D9F01D474000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 830 (turnip), Adreno 830 (qualcomm) |
| ROMANCE OF THE THREE KINGDOMS 8 REMAKE | `0100C2A01A730000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Romance of the Three Kingdoms XIV with Power Up Kit (KR) | `01006C5012DCE000` | Released | 0.2.3 | - | 3 | Supported | - | shaders | Adreno 840 (turnip) |
| ROMANCE OF THE THREE KINGDOMS XIV: Diplomacy and Strategy Expansion Pack | `0100ED7012DB2000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| ROMANCE OF THE THREE KINGDOMS XIV: Diplomacy and Strategy Expansion Pack Bundle (Asian version) | `0100CD4012DCA000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Romancing SaGa 2: Revenge of the Seven | `010045301B86C000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (qualcomm), Adreno 740 (turnip) |
| Rune Factory 3 Special | `0100E000191B4000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Rune Factory 5 | `01002F7013224000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Rune Factory: Guardians of Azuma | `01003AF0200B0000` | Released | 0.2.3 | - | 2 | Untested | - | recommend, fps, local-play, shaders | - |
| Sakuna: Of Rice and Ruin | `0100B1400E8FE000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Salt and Sanctuary | `0100D250083B4000` | Released | 0.2.3 | - | - | 1.0.0: Untested, 1.0.3: Verified | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Sam & Max: The Devil's Playhouse | `0100D5501857E000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Scott Pilgrim vs. The World: The Game | `0100394011C30000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 650 (turnip) |
| SD GUNDAM BATTLE ALLIANCE | `010080001783A000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 750 (turnip) |
| Sea of Stars | `01008C0016544000` | Released | 0.2.3 | - | - | 1.0.45861: Untested, 2.0.59001: Untested, 3.0.60151: Supported | - | recommend, fps, shaders | Adreno 750 (turnip), Adreno 750 (qualcomm) |
| Shantae: Half-Genie Hero | `0100AE0003424000` | Released | 0.2.3 | - | 3 | Supported | - | shaders | Adreno 740 (turnip) |
| Shin chan: Me and the Professor on Summer Vacation -The Endless Seven-Day Journey- | `01005F0017566000` | Released | 0.2.3 | - | 3 | Supported | - | fps, shaders | Adreno 740 (qualcomm), Adreno 740 (turnip) |
| Shin chan: Shiro and the Coal Town | `010049901D704000` | Released | 0.2.3 | - | 3 | Supported | - | shaders | Adreno 740 (qualcomm), Adreno 740 (turnip) |
| Shin Megami Tensei III Nocturne HD Remaster | `01003B0012DC2000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (turnip) |
| SHIN MEGAMI TENSEI V: Vengeance | `010069C01AB82000` | Released | 0.2.3 | - | - | Supported | - | fps, shaders | Adreno 740 (turnip), Adreno 750 (turnip) |
| SHIN MEGAMI TENSEI V: Vengeance (Asian release) | `0100FD401AB0E000` | Released | 0.2.3 | - | - | Supported | - | fps, shaders | Adreno 750 (turnip) |
| SHINOBI: Art of Vengeance | `010046701B488000` | Released | 0.2.3 | - | 3 | Supported | - | shaders | Adreno 740 (turnip) |
| Shovel Knight: Treasure Trove | `010057D0021E8000` | Coming | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Sid Meier's Civilization VI | `010044500C182000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Sid Meier's Civilization VII | `0100C3601518C000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Sifu | `01007B5017A12000` | Released | 0.2.3 | - | - | Verified | - | shaders | Adreno 830 (turnip), Adreno 830 (qualcomm) |
| SIGNALIS | `0100307018934000` | Released | 0.2.3 | - | 2 | Supported | - | recommend, shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Silver Pines | `0100D5B026844000` | Released | 0.2.3 | - | - | Verified | - | shaders | Adreno 740 (turnip) |
| Slots & Daggers | `0100A23026CF6000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 650 (turnip), Adreno 740 (qualcomm) |
| Sonic Frontiers | `01004AD014BF0000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Sonic Racing CrossWorlds | `01006E001823C000` | Released | 0.2.3 | - | 3 | Supported | - | fps, shaders | Adreno 740 (turnip) |
| Sonic Superstars | `01008F701C074000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| SONIC X SHADOW GENERATIONS | `01005EA01C0FC000` | Released | 0.2.3 | - | 1 | Supported | - | fps, shaders | Adreno 740 (turnip) |
| SONIC X SHADOW GENERATIONS - Sonic Generations | `01005EA01C0FC001` | Released | 0.2.3 | - | 1 | Experimental | - | shaders | Adreno 740 (turnip) |
| South Park: The Fractured but Whole | `01008F2005154000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| South Park: The Stick of Truth | `010095300B6A4000` | Released | 0.2.3 | - | - | Untested | patches | shaders | - |
| South Park™: The Stick Of Truth™ | `010043600B6A6000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Spiritfarer | `0100BD400DC52000` | Released | 0.2.3 | - | - | Verified | - | shaders | Adreno 735 (qualcomm), Adreno 735 (turnip) |
| SpongeBob SquarePants: The Cosmic Shake | `01009FB0172F4000` | Released | 0.2.3 | - | 3 | Supported | - | recommend, fps, shaders | Adreno 740 (turnip) |
| SpongeBob SquarePants: Titans of the Tide | `0100A0902789A000` | Released | 0.2.3 | - | - | Supported | - | fps, shaders | Adreno 830 (turnip) |
| Spyro Reignited Trilogy | `010077B00E046000` | Released | 0.3.0 | movies.eos-last-time | - | Supported | - | fps, shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| SPY×ANYA Operation Memories | `010089B01AB44000` | Released | 0.2.3 | - | - | Experimental | - | shaders | Adreno 740 (qualcomm), Adreno 740 (turnip) |
| Squeakross: Home Squeak Home | `0100E1D01EB2E000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Stacklands | `01008B701BEE8000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| STAR OCEAN First Departure R | `0100EBF00E702000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| STAR OCEAN THE SECOND STORY R | `010065301A2E0000` | Released | 0.2.3 | - | - | Supported | - | fps, shaders, prewarm | Adreno 740 (turnip) |
| Stardew Valley | `0100E65002BB8000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| SteamWorld Dig | `01009320084A4000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| SteamWorld Dig 2 | `0100CA9002322000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| SteamWorld Heist II | `010089C01E9CA000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| SteamWorld Heist: Ultimate Edition | `010016100A186000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| STEINS;GATE RE:BOOT | `01008BC024FDE000` | Released | 0.2.3 | - | - | 1.0.3: Untested, 1.0.4: Experimental | - | shaders | - |
| Steven Universe: Save the Light | `010008C00B2F2000` | Released | 0.2.3 | - | - | Supported | - | fps, shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Steven Universe: Unleash the Light | `0100599012F08000` | Released | 0.2.3 | - | - | Supported | - | fps, shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Story of Seasons - A Wonderful Life | `010076801929A000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Story of Seasons: Friends of Mineral Town | `0100ED400EEC2000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| STORY OF SEASONS: Grand Bazaar | `0100DAE01E4C8000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Stray | `010075101EF84000` | Released | 0.2.3 | - | - | Supported | patches | fps, shaders | Adreno 825 (turnip), Adreno 825 (qualcomm), Adreno 660 (turnip) |
| Streets of Rage 4 | `0100EC9010258000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Subnautica | `0100429011144000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Subnautica: Below Zero | `010014C011146000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Suikoden I&II HD Remaster | `01004BD017080000` | Released | 0.2.3 | - | - | Experimental | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| SUPER BOMBERMAN R 2 | `0100B87017D94000` | Released | 0.2.3 | - | 3 | Verified | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Super Mario 3D All-Stars | `010049900F546000` | Released | 0.2.3 | - | - | Experimental | - | shaders | Adreno 825 (turnip), Adreno 830 (qualcomm), Adreno 740 (turnip) |
| Super Mario 3D World + Bowser's Fury | `010028600EBDA000` | Released | 0.2.3 | - | - | 1.2.2: Supported, 1.1.0: Experimental | - | shaders | Adreno 740 (turnip) |
| Super Mario Bros. Wonder | `010015100B514000` | Released | 0.2.3 | - | - | 1.0.0: Untested, 1.0.1: Untested, 1.2.0: Untested, 1.2.1: Supported | - | fps, aspect, shaders, prewarm | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Super Mario Galaxy | `010099C022B96000` | Released | 0.2.3 | - | - | Broken | - | shaders | Adreno 740 (turnip), Adreno 830 (turnip) |
| Super Mario Galaxy 2 | `0100FD8022DAA000` | Released | 0.2.3 | - | - | Broken | - | shaders | Adreno 825 (turnip), Adreno 830 (turnip) |
| Super Mario Odyssey | `0100000000010000` | Released | 0.2.3 | - | - | 1.3.0: Untested, 1.4.1: Supported | - | aspect, shaders, prewarm | Adreno 740 (turnip), Adreno 830 (turnip), Adreno 830 (qualcomm) |
| Super Mario Party | `010036B0034E4000` | Coming | 0.3.0 | hid.vibration-session | - | Supported | - | shaders | Adreno 740 |
| Super Mario Party Jamboree | `0100965017338000` | Released | 0.2.3 | - | 2 | Supported | - | shaders | Adreno 740 (turnip), Adreno 830 (turnip) |
| Super Mario RPG | `0100BC0018138000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 830 (turnip), Adreno 740 (turnip) |
| Super Monkey Ball Banana Rumble | `010031F019294000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Super Nintendo Entertainment System - Nintendo Classics | `01008D300C50C000` | Released | 0.2.3 | - | - | Experimental | - | shaders | Adreno 825 (turnip) |
| SUPER ROBOT WARS 30 (Korean version) | `0100ECB0129BE000` | Released | 0.2.3 | - | - | Untested | - | recommend, shaders | - |
| SUPER ROBOT WARS X | `010026800E304000` | Released | 0.2.3 | - | 3 | Supported | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| SUPER ROBOT WARS Y | `010063301BD50000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 750 (qualcomm), Adreno 750 (turnip) |
| Super Smash Bros. Ultimate | `01006A800016E000` | Released | 0.2.3 | - | - | Experimental | - | shaders | Adreno 740 (turnip) |
| Taiko no Tatsujin: Drum 'n' Fun! | `01002C000B552000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 735 (turnip) |
| Taiko Risshiden V DX | `0100346017304000` | Released | 0.2.3 | - | - | Untested | patches | shaders | - |
| Tales from the Borderlands | `0100F0C011A68000` | Released | 0.2.3 | - | 3 | Untested | - | shaders | - |
| Tales of Berseria Remastered | `0100C2801F22C000` | Released | 0.2.3 | - | - | Untested | patches | shaders | - |
| Tales of Berseria Remastered (Asian version) | `01003FD01F22E000` | Released | 0.2.3 | - | - | Supported | patches | shaders | Adreno 830 (turnip) |
| Tales of Eternia Remastered | `010006E0230AC000` | Released | 0.2.3 | - | - | Supported | qcom-push-desc | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Tales of Vesperia: Definitive Edition | `01002C0008E52000` | Released | 0.2.3 | - | 3 | Supported | - | shaders | Adreno 830 (turnip) |
| Team Sonic Racing | `010092B0091D0000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 619 (turnip) |
| Teenage Mutant Ninja Turtles: Shredder's Revenge | `0100BB8017F24000` | Released | 0.2.3 | - | - | Experimental | - | fps, shaders | Adreno 830 (turnip) |
| Terminator 2D: NO FATE | `0100B51020B68000` | Released | 0.2.3 | - | - | Verified | - | shaders | Adreno 740 (turnip) |
| Tetris Effect: Connected | `0100DE501433A000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (turnip), Adreno 830 (turnip) |
| The Binding of Isaac: Afterbirth+ | `010021C000B6A000` | Released | 0.2.3 | - | - | Supported | - | fps, shaders | Adreno 740 (turnip) |
| The Binding of Isaac: Rebirth | `01009BC00C38A000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| The Great Ace Attorney Chronicles | `010036E00FB20000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 830 (turnip) |
| THE HOUSE OF THE DEAD 2: Remake | `01007A3024D10000` | Released | 0.2.3 | - | - | 1.0.0: Untested, 1.0.2: Experimental | - | recommend, shaders | Adreno 730 (turnip) |
| THE HOUSE OF THE DEAD: Remake | `010088401495E000` | Released | 0.2.3 | - | - | 1.0.0: Untested, 1.1.0: Experimental | - | recommend, shaders | Adreno 730 (turnip) |
| The Hundred Line -Last Defense Academy- | `010093C0215B4000` | Released | 0.2.3 | - | - | Supported | - | fps, shaders | Adreno 740 (qualcomm), Adreno 740 (turnip) |
| The Legend of Heroes: Trails beyond the Horizon | `01007B102141A000` | Released | 0.2.3 | - | - | Supported | d16-pass-end | fps, shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| The Legend of Heroes: Trails from Zero | `01001920156C2000` | Released | 0.3.0 | kit.guest_vulkan | - | Supported | guest-vulkan | shaders | Adreno 740 (turnip) |
| The Legend of Heroes: Trails into Reverie | `01008CB0156BC000` | Released | 0.2.3 | - | - | Untested | patches | shaders | - |
| The Legend of Heroes: Trails through Daybreak II | `0100F6701FED4000` | Released | 0.2.3 | - | - | Supported | d16-pass-end | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| The Legend of Heroes: Trails to Azure | `0100FBE015910000` | Released | 0.3.0 | kit.guest_vulkan | - | Supported | guest-vulkan | shaders | Adreno 740 (qualcomm), Adreno 740 (turnip) |
| The Legend of Zelda: Breath of the Wild | `01007EF00011E000` | Released | 0.2.3 | - | - | 1.9.0: Verified, 1.6.0: Supported | patches | fps, aspect, shaders | Adreno 740 (turnip), Adreno 740 (qualcomm), Adreno 840 (turnip), Adreno 830 (turnip), Adreno 710 (turnip), Adreno 810 (turnip) |
| The Legend of Zelda: Echoes of Wisdom | `01008CF01BAAC000` | Released | 0.2.3 | - | - | Supported | patches, firmware-fonts | fps, aspect, shaders | - |
| The Legend of Zelda: Link's Awakening | `01006BB00C6F0000` | Released | 0.2.3 | - | - | Supported | patches, extra-py | fps, aspect, shaders, prewarm | Adreno 740, Adreno 740 (turnip) |
| The Legend of Zelda: Skyward Sword HD | `01002DA013484000` | Released | 0.2.3 | - | - | Supported | - | fps, aspect, shaders, prewarm | Adreno 740 (turnip) |
| The Legend of Zelda: Tears of the Kingdom | `0100F2C0115B6000` | Released | 0.2.3 | - | - | Supported | patches | fps, aspect, shaders | Adreno 740 (turnip), Adreno 830 (turnip), Adreno 825 (turnip), Adreno 840 (turnip) |
| The Mortuary Assistant | `010068201A48C000` | Released | 0.2.3 | - | - | Supported | - | shaders | Mali-G720 (panvk) |
| The Rogue Prince of Persia | `01008D9022462000` | Released | 0.2.3 | - | 3 | Supported | - | fps, shaders | Adreno 740 (turnip) |
| The Stretchers | `0100AA400A238000` | Released | 0.2.3 | - | 3 | Supported | - | shaders | Adreno 740 (turnip) |
| The Walking Dead: The Complete First Season | `010029200B6AA000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 750 (turnip), Adreno 750 (qualcomm) |
| The War of Genesis: Remnants of Gray | `0100276019E96000` | Released | 0.2.3 | - | - | 1.0.0: Untested, 1.1.0: Supported | - | shaders | Adreno 750 (turnip) |
| The Witcher 3: Wild Hunt | `0100E67012924000` | Released | 0.2.3 | - | - | Experimental | - | fps, shaders | Adreno 740 (turnip) |
| The Witcher 3: Wild Hunt - Complete Edition | `01003D100E9C6000` | Released | 0.2.3 | - | - | Supported | - | fps, shaders, prewarm | Adreno 740 (turnip), Adreno 740 (qualcomm), Adreno 829 (turnip), Adreno 725 (turnip) |
| The Witcher 3: Wild Hunt - Complete Edition | `0100A0800E9C4000` | Released | 0.2.3 | - | - | Untested | - | fps, shaders | - |
| The World Ends with You -Final Remix- | `0100C1500B82E000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Tiebreak: Official Game of the ATP and WTA | `010008301AA96000` | Released | 0.2.3 | - | - | Supported | - | fps, shaders | Adreno 740 (turnip) |
| Tomb Raider: Definitive Edition | `0100092021C80000` | Released | 0.2.3 | - | - | Supported | qcom-push-desc | shaders | Adreno 750 (turnip), Adreno 750 (qualcomm), Adreno 830 (turnip) |
| Tomodachi Life: Living the Dream | `010051F0207B2000` | Released | 0.2.3 | - | - | Supported | - | aspect, shaders | Adreno 740 (turnip), Adreno 740 (qualcomm), Adreno 710 (turnip) |
| Tools Up! Ultimate Edition | `010075001CDAA000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (turnip) |
| Toy Story 3 Complete Edition | `01001DC025BC4000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Trails in the Sky 1st Chapter | `01002C9022770000` | Released | 0.2.3 | - | - | Supported | d16-pass-end | shaders, prewarm | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Trails in the Sky 1st Chapter (Asia) | `01001E9023920000` | Released | 0.2.3 | - | 1 | Experimental | d16-pass-end | shaders | Adreno 750 (turnip) |
| Trails in the Sky 2nd Chapter | `01007A2027548000` | Released | 0.2.3 | - | - | Supported | d16-pass-end | options, recommend, shaders | Adreno 650 (turnip), Adreno 650 (qualcomm), Adreno 740 |
| Trails in the Sky 2nd Chapter (Asia) | `0100E8B028B54000` | Released | 0.2.3 | - | 1 | Experimental | d16-pass-end | shaders | Adreno 750 (turnip) |
| TRIALS of MANA (Korean version) | `0100E2D00FE90000` | Released | 0.2.3 | - | - | Untested | - | options, recommend, shaders | - |
| TRIANGLE STRATEGY | `0100CC80140F8000` | Released | 0.2.3 | - | - | Supported | - | recommend, fps, shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| TSUKIHIME A piece of blue glass moon | `010057A01E4D4000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| TUNIC | `0100DA801624E000` | Released | 0.2.3 | - | - | Supported | - | fps, shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Twelve Minutes | `0100CD701434C000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Ultra Kaiju Monster Rancher | `01008E0019388000` | Released | 0.2.3 | - | - | Untested | patches | shaders | - |
| ULTRA STREET FIGHTER II: The Final Challengers | `01007330027EE000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| UNDER NIGHT IN-BIRTH Exe:Late[cl-r] | `010038C00EC34000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| UNDER NIGHT IN-BIRTH II Sys:Celes | `0100BD401D18A000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Unicorn Overlord | `010069401ADB8000` | Released | 0.2.3 | - | - | Supported | - | aspect, shaders, prewarm | Adreno 740 (turnip) |
| Unicorn Overlord (Asia) | `010054B01AD92000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 750 (turnip), Adreno 730 (turnip) |
| Unpacking | `0100701015846000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Untitled Goose Game | `010082400BCC6000` | Released | 0.2.3 | - | - | Experimental | - | fps, shaders | Adreno 750 (qualcomm), Adreno 750 (turnip) |
| Urban Jungle | `0100304027592000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Viewfinder | `0100F9D023176000` | Released | 0.2.3 | - | - | Experimental | - | shaders | Adreno 825 (turnip) |
| Village in the Shade | `0100254027E50000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Viractal | `0100FD501F95A000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Voxelgram | `0100082010A4E000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Warhammer Survivors | `0100CAA026246000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| WarioWare: Get It Together! | `0100563010E0C000` | Released | 0.2.3 | - | - | Experimental | - | shaders | Adreno 740 (turnip) |
| We Love Katamari REROLL + Royal Reverie | `010089D018D18000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Well Dweller | `0100217023F6C000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Wife Quest | `010082D014B98000` | Released | 0.2.3 | - | - | Untested | - | shaders | - |
| Wolfenstein II: The New Colossus | `01009040091E0000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 830 (turnip) |
| Woodo | `01001B90277BE000` | Released | 0.2.3 | - | 3 | Verified | - | shaders | Adreno 740 (turnip) |
| Xenoblade Chronicles 2 | `0100E95004038000` | Released | 0.2.3 | - | - | 2.1.0: Supported, 3.0.1: Untested | - | fps, shaders | Adreno 740 (turnip) |
| Xenoblade Chronicles 2 (Japan) | `0100F3400332C000` | Released | 0.2.3 | - | - | Supported | - | fps, shaders | Adreno 840 (turnip), Adreno 840 (qualcomm) |
| Xenoblade Chronicles 3 | `010074F013262000` | Released | 0.2.3 | - | - | Supported | - | fps, shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
| Xenoblade Chronicles X: Definitive Edition | `0100453019AA8000` | Released | 0.2.3 | - | - | Experimental | - | fps, aspect, shaders | - |
| Xenoblade Chronicles: Definitive Edition | `0100FF500E34A000` | Released | 0.2.3 | - | - | 1.1.2: Supported, 2.0.0: Untested | patches | options, recommend, fps, shaders | Adreno 740 (turnip), Adreno 740 (qualcomm), Adreno 840 (turnip) |
| Yakuza Kiwami | `0100C9801FEE6000` | Released | 0.2.3 | - | 3 | Untested | patches, extra-py | fps, shaders | - |
| Yoru, Tomosu | `0100C2901153C000` | Released | 0.2.3 | - | - | Untested | - | aspect, shaders | - |
| Yoshi's Crafted World | `01006000040C2000` | Released | 0.2.3 | - | - | Supported | - | fps, shaders, prewarm | Adreno 750 (turnip), Adreno 750 (qualcomm), Adreno 740 (turnip) |
| Ys Memoire: The Oath in Felghana | `0100F4001E3A0000` | Released | 0.2.3 | - | 3 | Supported | - | shaders | Adreno 740 (turnip) |
| Zombie Army 4: Dead War | `01000BF0152FA000` | Released | 0.2.3 | - | 2 | 1.0.0: Supported, 1.1.0: Untested | patches | options, recommend, shaders | Adreno 735 (turnip) |
| ŌKAMI HD | `0100276009872000` | Released | 0.2.3 | - | - | Supported | - | shaders | Adreno 740 (turnip), Adreno 740 (qualcomm) |
