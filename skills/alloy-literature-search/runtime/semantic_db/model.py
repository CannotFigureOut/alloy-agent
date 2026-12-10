"""Select a verified encoder from its local manifest, without mixing spaces."""
from __future__ import annotations

import json
from pathlib import Path

from .encoder import E5Encoder, ROOT
from .minilm_encoder import DEFAULT_MODEL_DIR, MiniLMEncoder, REPO as MINILM_REPO


def load_encoder(model_dir: str | Path = DEFAULT_MODEL_DIR,
                 threads: int = 4) -> E5Encoder | MiniLMEncoder:
    """Load MiniLM by default; explicit E5 paths still support older databases.

    The selected encoder validates its pinned revision and file checksums. The
    service additionally compares its complete metadata with the database, so
    selecting a directory never silently reinterprets vectors from another model.
    """
    model_dir = Path(model_dir)
    manifest_path = model_dir / "assets_manifest.json"
    if not manifest_path.is_file():
        raise FileNotFoundError(
            f"模型清单不存在: {manifest_path}；请先运行 python download_model.py，"
            "或用 --model-dir 指定与数据库匹配的模型目录")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    repo = manifest.get("repo")
    if repo == MINILM_REPO:
        return MiniLMEncoder(model_dir, threads=threads)
    if repo == "Xenova/multilingual-e5-small":
        return E5Encoder(model_dir, threads=threads)
    raise ValueError(f"不支持的模型仓库: {repo!r}；不能混用不同模型的向量")
