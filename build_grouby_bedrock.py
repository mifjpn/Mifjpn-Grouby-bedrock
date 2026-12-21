import uuid
import time
import shutil
import zipfile
from pathlib import Path

from grouby_solver import write_json_nobom
from grouby_assets import (
    build_grouby_hand_and_combat_animations,
    build_crystalline_frost_overlay,
    build_pack_icon,
)

BASE_DIR = Path.cwd()
PACK_DIR = BASE_DIR / "Mifjpn-Grouby-Bedrock"
MCPACK_PATH = BASE_DIR / "Mifjpn-Grouby-Bedrock.mcpack"


def package_mcpack(src_dir: Path, mcpack_path: Path):
    if mcpack_path.exists():
        mcpack_path.unlink()
    with zipfile.ZipFile(mcpack_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        for fp in sorted(src_dir.rglob("*")):
            if fp.is_file():
                zf.write(fp, fp.relative_to(src_dir).as_posix())


def main():
    t0 = time.perf_counter()
    if PACK_DIR.exists():
        shutil.rmtree(PACK_DIR)
    PACK_DIR.mkdir(parents=True, exist_ok=True)

    print("[1/3] Generating Grouby First-Person & Third-Person Brawler Punch / Footwork Molang Animations (Pocket & Desktop)...")
    build_grouby_hand_and_combat_animations(PACK_DIR)

    print("[2/3] Synthesizing 256x Crystalline Frost Screen Vignette & 128x Grouby Glove pack_icon.png...")
    build_crystalline_frost_overlay(PACK_DIR, res=256)
    build_pack_icon(PACK_DIR)

    print("[3/3] Writing manifest.json (min_engine_version: [1, 26, 0]) & packaging Mifjpn-Grouby-Bedrock.mcpack...")
    write_json_nobom(PACK_DIR / "manifest.json", {
        "format_version": 2,
        "header": {
            "name": "Mifjpn Grouby Punch & Hand Kinetics (Bedrock)",
            "description": "Clean-Room First/Third-Person Pugilist Punch Swing, Footwork Bob & Crystalline Frost Vignette for Bedrock & Pocket 26.0+",
            "uuid": str(uuid.uuid5(uuid.NAMESPACE_DNS, "mifjpn.grouby.bedrock.kinetics.header.v1")),
            "version": [1, 0, 0],
            "min_engine_version": [1, 26, 0]
        },
        "modules": [{
            "type": "resources",
            "uuid": str(uuid.uuid5(uuid.NAMESPACE_DNS, "mifjpn.grouby.bedrock.kinetics.module.v1")),
            "version": [1, 0, 0]
        }]
    })

    package_mcpack(PACK_DIR, MCPACK_PATH)
    elapsed = time.perf_counter() - t0
    print(f"[OK] Built {PACK_DIR.name} in {elapsed:.2f}s -> {MCPACK_PATH.name} ({MCPACK_PATH.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    main()