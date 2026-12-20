"""
Multilingual sentence embeddings (NEW: not part of the Qadam app).

Runs on CPU with sentence-transformers, from the isolated venv research_paper/.venv.
Model files are downloaded by scripts/download_models.sh into research_paper/models/<hf id>/
(pinned commit in REVISION) and loaded offline; vectors are cached in research_paper/cache/,
so nothing is written outside research_paper/.

Models (both free, open weights, ~470 MB each, 384-d):
  - sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2  (no prefixes)
  - intfloat/multilingual-e5-small  ("query: " / "passage: " prefixes, as its card requires)
"""

from __future__ import annotations

import hashlib
import os
import time

import numpy as np

from common import RP

os.environ.setdefault("HF_HOME", str(RP / ".hf_cache"))
os.environ.setdefault("HF_HUB_OFFLINE", "1")
MODEL_DIR = RP / "models"
os.environ.setdefault("TOKENIZERS_PARALLELISM", "false")
os.environ.setdefault("HF_HUB_DISABLE_TELEMETRY", "1")

CACHE = RP / "cache"

MODELS = {
    "MiniLM-L12 (multilingual)": {
        "hf": "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2",
        "q": "",
        "p": "",
    },
    "mE5-small": {"hf": "intfloat/multilingual-e5-small", "q": "query: ", "p": "passage: "},
}

_loaded: dict = {}


def available() -> bool:
    try:
        import sentence_transformers  # noqa: F401
    except Exception:  # noqa: BLE001
        return False
    return all((MODEL_DIR / m["hf"] / ".complete").exists() for m in MODELS.values())


def model(name: str):
    if name not in _loaded:
        from sentence_transformers import SentenceTransformer

        _loaded[name] = SentenceTransformer(str(MODEL_DIR / MODELS[name]["hf"]), device="cpu")
    return _loaded[name]


def model_info(name: str) -> dict:
    m = model(name)
    info = {
        "hf_id": MODELS[name]["hf"],
        "dim": m.get_sentence_embedding_dimension(),
        "max_seq_length": m.max_seq_length,
    }
    rev = MODEL_DIR / MODELS[name]["hf"] / "REVISION"
    info["revision"] = rev.read_text().strip() if rev.exists() else "unknown"
    return info


def encode(name: str, texts: list[str], kind: str) -> np.ndarray:
    """L2-normalised vectors; kind = 'q' (query) or 'p' (passage). Cached on disk."""
    prefix = MODELS[name][kind]
    full = [prefix + t for t in texts]
    key = hashlib.sha1(("\x00".join([MODELS[name]["hf"]] + full)).encode("utf-8")).hexdigest()[:16]
    CACHE.mkdir(exist_ok=True)
    path = CACHE / f"{key}.npy"
    if path.exists():
        return np.load(path)
    vecs = model(name).encode(full, batch_size=64, normalize_embeddings=True,
                              show_progress_bar=False, convert_to_numpy=True)
    np.save(path, vecs.astype(np.float32))
    return vecs.astype(np.float32)


def single_query_latency_ms(name: str, texts: list[str], n: int = 50) -> list[float]:
    """Encode queries one at a time (batch size 1), as the app would at request time."""
    m = model(name)
    prefix = MODELS[name]["q"]
    m.encode([prefix + texts[0]], normalize_embeddings=True)  # warm-up
    out = []
    for t in texts[:n]:
        t0 = time.perf_counter()
        m.encode([prefix + t], normalize_embeddings=True, show_progress_bar=False)
        out.append((time.perf_counter() - t0) * 1000)
    return out
