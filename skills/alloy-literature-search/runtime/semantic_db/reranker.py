"""Local query/passage cross-encoder; scores are relevance logits, not facts."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import numpy as np
import onnxruntime as ort
from tokenizers import Tokenizer

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_RERANKER_DIR = ROOT/'models/mmarco-mMiniLMv2-L12-H384-v1'
REPO = 'cross-encoder/mmarco-mMiniLMv2-L12-H384-v1'
REVISION = '1427fd652930e4ba29e8149678df786c240d8825'
MODEL_FILE = 'onnx/model_quint8_avx2.onnx'


class PassageReranker:
    def __init__(self, model_dir: str | Path = DEFAULT_RERANKER_DIR, threads: int = 4):
        self.model_dir = Path(model_dir)
        path = self.model_dir/'assets_manifest.json'
        if not path.is_file():
            raise FileNotFoundError('重排序模型缺失，请先运行 python download_reranker.py')
        self.assets = json.loads(path.read_text(encoding='utf-8'))
        if self.assets.get('repo') != REPO or self.assets.get('revision') != REVISION:
            raise ValueError('重排序模型的固定版本不匹配')
        files = {f['path']:f for f in self.assets['files']}
        for name in ('config.json', 'tokenizer.json', MODEL_FILE):
            with (self.model_dir/name).open('rb') as handle:
                digest = hashlib.file_digest(handle, 'sha256').hexdigest()
            if name not in files or digest != files[name]['sha256']:
                raise ValueError(f'重排序模型校验失败: {name}')
        self.tokenizer = Tokenizer.from_file(str(self.model_dir/'tokenizer.json'))
        self.tokenizer.no_padding()
        self.tokenizer.no_truncation()
        self.max_tokens = 512
        config = json.loads((self.model_dir/'config.json').read_text(encoding='utf-8'))
        self.pad_id = int(config.get('pad_token_id',1))
        options = ort.SessionOptions()
        options.intra_op_num_threads = threads
        options.inter_op_num_threads = 1
        self.session = ort.InferenceSession(str(self.model_dir/MODEL_FILE),
                                            sess_options=options, providers=['CPUExecutionProvider'])
        self.input_names = {i.name for i in self.session.get_inputs()}

    def metadata(self):
        files = {f['path']:f for f in self.assets['files']}
        return {'model_id':'mmarco-mMiniLMv2-L12-H384-v1-onnx-quint8-1427fd6',
                'repo':REPO,'revision':REVISION,'model_sha256':files[MODEL_FILE]['sha256'],
                'tokenizer_sha256':files['tokenizer.json']['sha256'],
                'max_pair_tokens':self.max_tokens,'score':'raw relevance logit',
                'provider':'CPUExecutionProvider'}

    def pair_token_count(self, query: str, passage: str) -> int:
        return len(self.tokenizer.encode(query,passage,add_special_tokens=True).ids)

    def score(self, query: str, passages: list[str], batch_size: int = 8) -> np.ndarray:
        if not query.strip():
            raise ValueError('查询不能为空')
        if type(batch_size) is not int or batch_size < 1:
            raise ValueError('batch_size must be positive')
        result=[]
        for offset in range(0,len(passages),batch_size):
            pairs = self.tokenizer.encode_batch([(query,p) for p in passages[offset:offset+batch_size]],
                                                add_special_tokens=True)
            if any(len(p.ids)>self.max_tokens for p in pairs):
                raise ValueError('问题与证据超过重排序模型512 token预算；必须缩短证据窗口')
            width=max(len(p.ids) for p in pairs)
            ids=np.full((len(pairs),width),self.pad_id,dtype=np.int64)
            mask=np.zeros_like(ids)
            types=np.zeros_like(ids)
            for i,pair in enumerate(pairs):
                n=len(pair.ids)
                ids[i,:n]=pair.ids
                mask[i,:n]=pair.attention_mask
                types[i,:n]=pair.type_ids
            feed={'input_ids':ids,'attention_mask':mask,'token_type_ids':types}
            logits=self.session.run(None,{k:v for k,v in feed.items() if k in self.input_names})[0]
            values=np.asarray(logits,dtype=np.float32)
            if values.shape != (len(pairs),1) or not np.isfinite(values).all():
                raise ValueError(f'Invalid reranker output: {values.shape}')
            result.append(values[:,0])
        return np.concatenate(result) if result else np.empty(0,dtype=np.float32)
