# Mifjpn Grouby Punch & Hand Kinetics — Bedrock Edition

![Bedrock](https://img.shields.io/badge/Bedrock_%26_Pocket-26.0%2B-0078D4?style=flat-square)
![Engine](https://img.shields.io/badge/min__engine__version-1.26.0-1f6feb?style=flat-square)
![Kinetics](https://img.shields.io/badge/Hand_Kinetics-1st_%26_3rd_Person_Brawler_Molang-dc2626?style=flat-square)
![Mobile](https://img.shields.io/badge/ARM_%2F_Pocket-Skin_Safe_Animation_Pool-16a34a?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-2ea043?style=flat-square)

Procedural **Clean-Room First-Person & Third-Person Pugilist Punch Swing, Footwork Bob & 256x256 Crystalline Frost Vignette (`Mifjpn-Grouby-Bedrock.mcpack`)** engineered from scratch for **Minecraft Bedrock & Pocket Edition 26.0+** (`min_engine_version: 1.26.0`).

外部アセットや第三者コードを一切使用せず、**1人称の素手ボクサー構え・移動フットワーク揺れ・手首のひねりが効いたコークスクリューパンチスイング、3人称＆ペーパードール連動の体幹回旋パンチモーション**、および 256x256 樹枝状氷結晶の粉雪凍結オーバーレイ（`powder_snow_outline.png`）を `NumPy` + `Pillow` から自動合成するパック（MITライセンス）です。

---

## Key Features / 技術仕様

* **First-Person Empty-Hand Stance, Footwork & CorkscrewJab (`animations/mifjpn_grouby_firstperson.animation.json`)**
  * Overrides `animation.player.first_person.empty_hand`, `walk`, and `attack_rotation` via Bedrock's animation pool without replacing `player.entity.json`, maintaining broad compatibility with custom skins, capes, and Geyser servers on both Desktop and Pocket (ARM) devices.
* **Third-Person & Paper-Doll Torso Rotation & Counter-Guard (`animations/mifjpn_grouby_humanoid.animation.json`)**
  * Adds dynamic torso twist and off-hand counter-guard retraction during `animation.humanoid.attack.rotations`.
* **256x256 Procedural Dendritic Frost Vignette (`textures/misc/powder_snow_outline.png`)**
  * Synthesized from multi-octave radial fBm rime crystal fields.

---

## License

MIT License