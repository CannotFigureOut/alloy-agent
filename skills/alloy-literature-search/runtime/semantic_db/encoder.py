"""Pinned multilingual E5 ONNX inference; no API or network calls."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import numpy as np
import onnxruntime as ort
from tokenizers import Tokenizer

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_MODEL_DIR = ROOT / "models" / "multilingual-e5-small"
MODEL_ID = "multilingual-e5-small-onnx-int8-761b726-v1"


class E5Encoder:
    def __init__(self, model_dir: str | Path = DEFAULT_MODEL_DIR, threads: int = 4):
        self.model_dir = Path(model_dir)
        manifest_path = self.model_dir / "assets_manifest.json"
        if not manifest_path.exists():
            raise FileNotFoundError("模型文件缺失，请先运行 python download_model.py")
        self.assets = json.loads(manifest_path.read_text(encoding="utf-8"))
        if (self.assets.get("repo") != "Xenova/multilingual-e5-small" or
                self.assets.get("revision") != "761b726dd34fb83930e26aab4e9ac3899aa1fa78"):
            raise ValueError("模型版本与编码器不匹配，不能混用不同模型的向量")
        assets_by_path = {item["path"]: item for item in self.assets["files"]}
        self.model_file = self.assets.get("inference_file", "onnx/model_quantized.onnx")
        if self.model_file not in ("onnx/model_quantized.onnx", "onnx/model_fp16.onnx"):
            raise ValueError("不支持的模型权重文件")
        self.is_fp16 = self.model_file.endswith("model_fp16.onnx")
        for relative in ("config.json", "tokenizer.json", self.model_file):
            with (self.model_dir / relative).open("rb") as handle:
                digest = hashlib.file_digest(handle, "sha256").hexdigest()
            if digest != assets_by_path[relative]["sha256"]:
                raise ValueError(f"模型文件校验失败: {relative}")
        self.tokenizer = Tokenizer.from_file(str(self.model_dir / "tokenizer.json"))
        # Token budgets are enforced by the chunker. Never silently truncate.
        self.tokenizer.no_truncation()
        self.tokenizer.no_padding()
        config = json.loads((self.model_dir / "config.json").read_text(encoding="utf-8"))
        self.dimensions = int(config.get("hidden_size", 384))
        self.max_tokens = 512
        self.pad_id = int(config.get("pad_token_id", 1))
        options = ort.SessionOptions()
        options.intra_op_num_threads = threads
        options.inter_op_num_threads = 1
        self.session = ort.InferenceSession(
            str(self.model_dir / self.model_file),
            sess_options=options, providers=["CPUExecutionProvider"])
        self.input_names = {item.name for item in self.session.get_inputs()}
        self.output_names = [item.name for item in self.session.get_outputs()]

    def token_count(self, text: str) -> int:
        return len(self.tokenizer.encode(text, add_special_tokens=True).ids)

    def metadata(self) -> dict:
        file_info = {item["path"]: item for item in self.assets["files"]}
        return {"model_id": ("multilingual-e5-small-onnx-fp16-761b726-v1" if self.is_fp16 else MODEL_ID), "repo": self.assets["repo"],
                "revision": self.assets["revision"],
                "original_model": self.assets["original_model"],
                "dimensions": self.dimensions, "max_tokens": self.max_tokens,
                "pooling": "attention-mask mean over last_hidden_state",
                "normalization": "L2", "dtype": "float32",
                "model_sha256": file_info[self.model_file]["sha256"],
                "tokenizer_sha256": file_info["tokenizer.json"]["sha256"],
                "passage_prefix": "passage: ", "query_prefix": "query: ",
                "provider": "CPUExecutionProvider", "quantization": "float16 weights" if self.is_fp16 else "int8"}

    def encode(self, texts: list[str], batch_size: int = 8) -> np.ndarray:
        """Texts already include the E5 query:/passage: prefix."""
        if batch_size < 1:
            raise ValueError("batch_size must be positive")
        if not texts:
            return np.empty((0, self.dimensions), dtype=np.float32)
        result = []
        for start in range(0, len(texts), batch_size):
            encoded = self.tokenizer.encode_batch(texts[start:start + batch_size])
            if any(len(item.ids) > self.max_tokens for item in encoded):
                raise ValueError("输入超过模型512 token上限；应重新分片，不能静默截断")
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
            if hidden.ndim != 3 or hidden.shape[-1] != self.dimensions:
                raise ValueError(f"Unexpected ONNX output: {hidden.shape}")
            weights = mask[..., None].astype(np.float32)
            vectors = (hidden * weights).sum(axis=1) / weights.sum(axis=1).clip(min=1)
            norms = np.linalg.norm(vectors, axis=1, keepdims=True)
            if not np.isfinite(vectors).all() or np.any(norms <= 0):
                raise ValueError("模型生成了无效向量")
            result.append((vectors / norms).astype(np.float32))
        return np.concatenate(result, axis=0)

    def encode_query(self, question: str) -> np.ndarray:
        if not question.strip():
            raise ValueError("查询不能为空")
        return self.encode(["query: " + question.strip()])[0]
