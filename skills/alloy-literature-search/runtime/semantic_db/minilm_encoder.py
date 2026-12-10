"""Pinned multilingual MiniLM ONNX inference for Chinese/English retrieval."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import numpy as np
import onnxruntime as ort
from tokenizers import Tokenizer

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_MODEL_DIR = ROOT / "models" / "paraphrase-multilingual-MiniLM-L12-v2"
REPO = "Xenova/paraphrase-multilingual-MiniLM-L12-v2"
REVISION = "b9e20f0c6dd7e5f88c72259765011e6a3a9196bc"
ORIGINAL_MODEL = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
MODEL_ID = "paraphrase-multilingual-minilm-l12-v2-onnx-int8-b9e20f0-v1"


class MiniLMEncoder:
    """Sentence-transformers mean pooling, explicit 128-token budget, L2 norm.

    MiniLM uses the same unprefixed text format for passages and queries. The
    tokenizer counts special tokens toward the original model's 128-token
    sentence budget; exceeding this budget raises an error instead of losing
    part of the source silently.
    """

    def __init__(self, model_dir: str | Path = DEFAULT_MODEL_DIR, threads: int = 4):
        self.model_dir = Path(model_dir)
        manifest_path = self.model_dir / "assets_manifest.json"
        if not manifest_path.exists():
            raise FileNotFoundError(f"MiniLM 模型文件缺失: {manifest_path}")
        if threads < 1:
            raise ValueError("threads must be positive")
        self.assets = json.loads(manifest_path.read_text(encoding="utf-8"))
        if (self.assets.get("repo") != REPO or
                self.assets.get("revision") != REVISION or
                self.assets.get("original_model") != ORIGINAL_MODEL):
            raise ValueError("模型版本与 MiniLM 编码器不匹配，不能混用不同模型的向量")
        assets_by_path = {item["path"]: item for item in self.assets["files"]}
        for relative in ("config.json", "tokenizer.json", "onnx/model_quantized.onnx"):
            if relative not in assets_by_path:
                raise ValueError(f"模型清单缺少文件校验值: {relative}")
            with (self.model_dir / relative).open("rb") as handle:
                digest = hashlib.file_digest(handle, "sha256").hexdigest()
            if digest != assets_by_path[relative]["sha256"]:
                raise ValueError(f"模型文件校验失败: {relative}")
        self.tokenizer = Tokenizer.from_file(str(self.model_dir / "tokenizer.json"))
        self.tokenizer.no_truncation()
        self.tokenizer.no_padding()
        config = json.loads((self.model_dir / "config.json").read_text(encoding="utf-8"))
        self.dimensions = int(config.get("hidden_size", 384))
        if self.dimensions != 384:
            raise ValueError("Pinned MiniLM model must produce 384 dimensions")
        # SentenceTransformer's max_seq_length is stricter than the underlying
        # transformer's position limit and must also govern document chunking.
        self.max_tokens = 128
        self.pad_id = int(config.get("pad_token_id", 1))
        options = ort.SessionOptions()
        options.intra_op_num_threads = threads
        options.inter_op_num_threads = 1
        self.session = ort.InferenceSession(
            str(self.model_dir / "onnx" / "model_quantized.onnx"),
            sess_options=options, providers=["CPUExecutionProvider"])
        self.input_names = {item.name for item in self.session.get_inputs()}
        self.output_names = [item.name for item in self.session.get_outputs()]

    def token_count(self, text: str) -> int:
        return len(self.tokenizer.encode(text, add_special_tokens=True).ids)

    def metadata(self) -> dict:
        files = {item["path"]: item for item in self.assets["files"]}
        return {
            "model_id": MODEL_ID, "repo": REPO, "revision": REVISION,
            "original_model": ORIGINAL_MODEL,
            "dimensions": self.dimensions, "max_tokens": self.max_tokens,
            "pooling": "attention-mask mean over last_hidden_state",
            "normalization": "L2", "dtype": "float32",
            "model_sha256": files["onnx/model_quantized.onnx"]["sha256"],
            "tokenizer_sha256": files["tokenizer.json"]["sha256"],
            "passage_prefix": "", "query_prefix": "",
            "provider": "CPUExecutionProvider", "quantization": "int8",
        }

    def encode(self, texts: list[str], batch_size: int = 8) -> np.ndarray:
        """Encode already formatted, unprefixed texts without truncation."""
        if batch_size < 1:
            raise ValueError("batch_size must be positive")
        if not texts:
            return np.empty((0, self.dimensions), dtype=np.float32)
        result = []
        for start in range(0, len(texts), batch_size):
            encoded = self.tokenizer.encode_batch(texts[start:start + batch_size],
                                                  add_special_tokens=True)
            if any(len(item.ids) > self.max_tokens for item in encoded):
                raise ValueError("输入超过模型128 token上限；应重新分片，不能静默截断")
            width = max(len(item.ids) for item in encoded)
            ids = np.full((len(encoded), width), self.pad_id, dtype=np.int64)
            mask = np.zeros_like(ids)
            types = np.zeros_like(ids)
            for row, item in enumerate(encoded):
                count = len(item.ids)
                ids[row, :count] = item.ids
                mask[row, :count] = item.attention_mask
                types[row, :count] = item.type_ids
            inputs = {"input_ids": ids, "attention_mask": mask, "token_type_ids": types}
            outputs = self.session.run(None, {key: value for key, value in inputs.items()
                                               if key in self.input_names})
            hidden = np.asarray(outputs[0], dtype=np.float32)
            if (hidden.ndim != 3 or hidden.shape[:2] != ids.shape or
                    hidden.shape[-1] != self.dimensions):
                raise ValueError(f"Unexpected ONNX output: {hidden.shape}")
            weights = mask[..., None].astype(np.float32)
            if np.any(weights.sum(axis=1) == 0):
                raise ValueError("Tokenizer produced an empty attention mask")
            vectors = (hidden * weights).sum(axis=1) / weights.sum(axis=1)
            norms = np.linalg.norm(vectors, axis=1, keepdims=True)
            if not np.isfinite(vectors).all() or np.any(norms <= 0):
                raise ValueError("模型生成了无效向量")
            result.append((vectors / norms).astype(np.float32))
        return np.concatenate(result, axis=0)

    def encode_query(self, question: str) -> np.ndarray:
        if not question.strip():
            raise ValueError("查询不能为空")
        return self.encode([question.strip()])[0]
