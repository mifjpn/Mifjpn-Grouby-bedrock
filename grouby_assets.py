from pathlib import Path
import numpy as np
from PIL import Image

from grouby_solver import fbm_2d, write_json_nobom


def build_grouby_hand_and_combat_animations(pack_root: Path):
    anim_dir = pack_root / "animations"

    fp_kinetics = {
        "format_version": "1.8.0",
        "animations": {
            "animation.player.first_person.empty_hand": {
                "loop": True,
                "bones": {
                    "rightarm": {
                        "position": [
                            "13.2 + math.sin(q.life_time * 105.0) * 0.18",
                            "-9.4 + math.cos(q.life_time * 140.0) * 0.24 - (q.is_sneaking ? 1.1 : 0.0)",
                            "-11.6 + (q.is_sprinting ? -0.9 : 0.0)"
                        ],
                        "rotation": [
                            "96.0 + math.sin(q.life_time * 140.0) * 1.4 + (q.is_sneaking ? 7.0 : 0.0)",
                            "-38.0 + math.cos(q.life_time * 105.0) * 1.2",
                            "114.0"
                        ]
                    }
                }
            },
            "animation.player.first_person.walk": {
                "loop": True,
                "bones": {
                    "leftarm": {
                        "position": [
                            "math.sin(-q.walk_distance * 180.0) * q.modified_move_speed * 1.15",
                            "-math.abs(math.cos(-q.walk_distance * 180.0)) * q.modified_move_speed * 1.35",
                            "0.0"
                        ]
                    },
                    "rightarm": {
                        "position": [
                            "math.sin(-q.walk_distance * 180.0) * q.modified_move_speed * 1.25",
                            "-math.abs(math.cos(-q.walk_distance * 180.0)) * q.modified_move_speed * 1.45",
                            "-math.abs(math.sin(-q.walk_distance * 180.0)) * q.modified_move_speed * 0.65"
                        ],
                        "rotation": [
                            "math.cos(-q.walk_distance * 180.0) * q.modified_move_speed * 4.5",
                            "0.0",
                            "math.sin(-q.walk_distance * 180.0) * q.modified_move_speed * 3.0"
                        ]
                    }
                }
            },
            "animation.player.first_person.attack_rotation": {
                "loop": True,
                "bones": {
                    "rightarm": {
                        "position": [
                            "math.clamp(-14.5 * math.sin(math.sqrt(variable.attack_time) * 180.0), -16.0, 4.0)",
                            "math.sin(math.sqrt(variable.attack_time) * 360.0) * 4.8",
                            "-7.8 * math.sin(math.sqrt(variable.attack_time) * 180.0)"
                        ],
                        "rotation": [
                            "math.sin(math.sqrt(variable.attack_time) * 180.0) * -68.0",
                            "math.sin(math.sqrt(variable.attack_time) * 360.0) * 26.0",
                            "math.sin(variable.attack_time * 180.0) * -32.0"
                        ]
                    }
                }
            },
            "animation.player.first_person.vr_attack_rotation": {
                "loop": True,
                "bones": {
                    "rightarm": {
                        "position": [
                            "5.0 * math.sin(variable.first_person_rotation_factor * variable.attack_time * 112.0)",
                            "(math.sin(variable.first_person_rotation_factor * (1.0 - variable.attack_time) * (1.0 - variable.attack_time) * 200.0) - 0.8) * 8.75 + 5.0",
                            "math.sin(variable.first_person_rotation_factor * variable.attack_time * 120.0) * 15.0"
                        ],
                        "rotation": [
                            "30.7 * math.sin(variable.first_person_rotation_factor * variable.attack_time * -180.0 - 45.0) * 1.5",
                            "0.0",
                            "21.8 * math.sin(variable.first_person_rotation_factor * variable.attack_time * 200.0 + 30.0) * 1.25"
                        ]
                    }
                }
            }
        }
    }
    write_json_nobom(anim_dir / "mifjpn_grouby_firstperson.animation.json", fp_kinetics)

    tp_kinetics = {
        "format_version": "1.8.0",
        "animations": {
            "animation.humanoid.attack.rotations": {
                "loop": True,
                "bones": {
                    "body": {
                        "rotation": [
                            "0.0",
                            "math.sin(math.sqrt(variable.attack_time) * 360.0) * 18.5 - this",
                            "0.0"
                        ]
                    },
                    "leftarm": {
                        "rotation": [
                            "math.sin(math.sqrt(variable.attack_time) * 360.0) * 16.0 - (variable.attack_time > 0.0 ? 18.0 * math.sin(variable.attack_time * 180.0) : 0.0)",
                            "0.0",
                            "variable.attack_time > 0.0 ? -10.0 * math.sin(variable.attack_time * 180.0) : 0.0"
                        ]
                    },
                    "rightarm": {
                        "rotation": [
                            "math.sin(1.0 - math.pow(1.0 - variable.attack_time, 3.0) * 180.0) * (variable.is_brandishing_spear || variable.is_holding_spyglass ? -1.0 : 1.0)",
                            "variable.is_brandishing_spear || variable.is_holding_spyglass ? 0.0 : (math.sin(math.sqrt(variable.attack_time) * 360.0) * 28.0)",
                            "variable.attack_time > 0.0 ? math.sin(variable.attack_time * 180.0) * -14.0 : 0.0"
                        ]
                    }
                }
            }
        }
    }
    write_json_nobom(anim_dir / "mifjpn_grouby_humanoid.animation.json", tp_kinetics)


def build_crystalline_frost_overlay(pack_root: Path, res: int = 256):
    misc_dir = pack_root / "textures" / "misc"
    misc_dir.mkdir(parents=True, exist_ok=True)

    yy, xx = np.meshgrid(np.linspace(-1.0, 1.0, res, dtype=np.float32), np.linspace(-1.0, 1.0, res, dtype=np.float32), indexing="ij")
    edge_dist = np.maximum(np.abs(xx), np.abs(yy))
    corner_boost = (xx * xx) * (yy * yy) * 0.35
    ang = np.arctan2(yy, xx)

    n_coarse = fbm_2d(xx * 6.5 + 2.1, yy * 6.5 + 1.4, octaves=4, seed=311)
    n_dendrite = fbm_2d(np.cos(ang * 12.0) * 3.5 + xx * 18.0, np.sin(ang * 12.0) * 3.5 + yy * 18.0, octaves=4, seed=347)
    n_spark = fbm_2d(xx * 36.0, yy * 36.0, octaves=3, seed=379)

    rime_reach = edge_dist + corner_boost + (n_coarse - 0.5) * 0.24 + (n_dendrite - 0.5) * 0.18
    alpha_f = np.clip((rime_reach - 0.64) / 0.34, 0.0, 1.0)
    alpha_f = np.power(alpha_f, 1.35) * (0.68 + 0.32 * n_dendrite)

    crystal_col = (
        np.array([0.74, 0.90, 0.99], np.float32) * (0.76 + 0.24 * n_dendrite[..., None])
        + np.array([0.96, 0.99, 1.00], np.float32) * np.power(n_spark, 2.2)[..., None] * 0.45
    )

    rgba = np.concatenate([
        np.clip(np.rint(np.clip(crystal_col, 0.0, 1.0) * 255.0), 0, 255).astype(np.uint8),
        np.clip(np.rint(np.clip(alpha_f, 0.0, 1.0) * 255.0), 0, 255).astype(np.uint8)[..., None]
    ], axis=-1)
    Image.fromarray(rgba).save(misc_dir / "powder_snow_outline.png", format="PNG", compress_level=5)


def build_pack_icon(pack_root: Path):
    res = 128
    yy, xx = np.meshgrid(np.linspace(-1.0, 1.0, res, dtype=np.float32), np.linspace(-1.0, 1.0, res, dtype=np.float32), indexing="ij")
    r = np.sqrt(xx * xx + yy * yy)
    n_l = fbm_2d(xx * 14.0 + 2.0, yy * 14.0 + 1.0, octaves=4, seed=419)

    bg = (
        np.array([0.07, 0.06, 0.09], np.float32) * (1.0 - np.clip(r * 0.55, 0.0, 0.74))[..., None]
        + np.array([0.52, 0.16, 0.12], np.float32) * np.exp(-(r ** 2) * 2.0)[..., None] * 0.66
    )
    border = ((np.abs(xx) > 0.92) | (np.abs(yy) > 0.92)) & ((np.abs(xx) < 0.97) & (np.abs(yy) < 0.97))
    bg = np.where(border[..., None], np.array([0.94, 0.72, 0.24], np.float32), bg)

    sx, sy = xx - 0.14, yy + 0.18
    sr = np.sqrt(sx * sx + sy * sy)
    sang = np.arctan2(sy, sx)
    rays = np.cos(sang * 8.0) * 0.14
    in_burst = (sr <= 0.66 + rays) & (sr >= 0.36 + rays * 0.5)

    gx = xx * 0.86 - yy * 0.50 + 0.04
    gy = xx * 0.50 + yy * 0.86 - 0.04

    d_fist = (gx / 0.38) ** 2 + ((gy + 0.10) / 0.33) ** 2
    in_fist = d_fist <= 1.0
    d_thumb = ((gx + 0.30) / 0.16) ** 2 + ((gy + 0.02) / 0.22) ** 2
    in_thumb = d_thumb <= 1.0
    in_cuff = (np.abs(gx) <= 0.27) & (gy >= 0.18) & (gy <= 0.54)
    in_strap = (np.abs(gx) <= 0.29) & (np.abs(gy - 0.26) <= 0.065)

    studs = np.zeros((res, res), dtype=bool)
    for kx in (-0.21, -0.07, 0.07, 0.21):
        studs |= (((gx - kx) / 0.052) ** 2 + ((gy + 0.30) / 0.052) ** 2) <= 1.0

    dome = np.sqrt(np.clip(1.0 - np.minimum(d_fist, 1.0), 0.0, 1.0))
    spec = np.exp(-(((gx + 0.10) / 0.15) ** 2 + ((gy + 0.20) / 0.12) ** 2))
    glove_col = (
        np.array([0.74, 0.18, 0.15], np.float32) * (0.50 + 0.58 * dome[..., None]) * (0.86 + 0.26 * n_l[..., None])
        + np.array([1.00, 0.82, 0.64], np.float32) * spec[..., None] * 0.45
    )
    cuff_col = np.array([0.36, 0.22, 0.13], np.float32) * (0.76 + 0.34 * n_l[..., None])
    brass_col = np.array([0.96, 0.78, 0.28], np.float32) * (0.85 + 0.25 * n_l[..., None])

    canvas = bg.copy()
    canvas = np.where(in_burst[..., None], np.array([1.00, 0.84, 0.32], np.float32), canvas)
    canvas = np.where(in_cuff[..., None], np.clip(cuff_col, 0.0, 1.0), canvas)
    canvas = np.where((in_fist | in_thumb)[..., None], np.clip(glove_col, 0.0, 1.0), canvas)
    canvas = np.where(in_strap[..., None], np.clip(brass_col * 0.90, 0.0, 1.0), canvas)
    canvas = np.where(studs[..., None], np.clip(brass_col * 1.08, 0.0, 1.0), canvas)

    u8 = np.concatenate([np.clip(np.rint(np.clip(canvas, 0.0, 1.0) * 255.0), 0, 255).astype(np.uint8), np.full((res, res, 1), 255, dtype=np.uint8)], axis=-1)
    Image.fromarray(u8).save(pack_root / "pack_icon.png", format="PNG", compress_level=5)