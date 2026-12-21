import json
from pathlib import Path
import numpy as np


def write_json_nobom(path: Path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")


def hash2(ix: np.ndarray, iy: np.ndarray, seed: int) -> np.ndarray:
    n = (ix * 73856093) ^ (iy * 19349663) ^ (seed * 83492791)
    n = (n ^ (n >> 13)) * 1274126177
    n = (n ^ (n >> 16)) & 0x7FFFFFFF
    return n.astype(np.float32) / 2147483647.0


def value_noise_2d(x: np.ndarray, y: np.ndarray, seed: int) -> np.ndarray:
    xi = np.floor(x).astype(np.int64)
    yi = np.floor(y).astype(np.int64)
    xf = (x - np.floor(x)).astype(np.float32)
    yf = (y - np.floor(y)).astype(np.float32)
    u = xf * xf * (3.0 - 2.0 * xf)
    v = yf * yf * (3.0 - 2.0 * yf)
    c00, c10 = hash2(xi, yi, seed), hash2(xi + 1, yi, seed)
    c01, c11 = hash2(xi, yi + 1, seed), hash2(xi + 1, yi + 1, seed)
    return (c00 * (1.0 - u) + c10 * u) * (1.0 - v) + (c01 * (1.0 - u) + c11 * u) * v


def fbm_2d(x: np.ndarray, y: np.ndarray, octaves: int = 4, seed: int = 257) -> np.ndarray:
    val = np.zeros_like(x, dtype=np.float32)
    amp, freq = 0.5, 1.0
    for i in range(octaves):
        val += amp * value_noise_2d(x * freq, y * freq, seed + i * 37)
        freq *= 2.0
        amp *= 0.5
    return val