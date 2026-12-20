"""Dependency-light callable skill. Inference runs in the library's Python env."""
from __future__ import annotations

import asyncio
from contextlib import redirect_stdout
import importlib
import io
import json
import os
from pathlib import Path
import subprocess
import sys

SKILL_DIR = Path(__file__).resolve().parent
SKILL_ID = 'alloy-literature-search'
WORKER_TIMEOUT_SECONDS = 180
LFS_POINTER_PREFIX = b'version https://git-lfs.github.com/spec/v1'
REQUIRED_RUNTIME_FILES = (
    'semantic_db/skill_api.py',
    'data/alloy_literature.sqlite',
    'models/paraphrase-multilingual-MiniLM-L12-v2/config.json',
    'models/paraphrase-multilingual-MiniLM-L12-v2/tokenizer.json',
    'models/paraphrase-multilingual-MiniLM-L12-v2/onnx/model_quantized.onnx',
)
RERANKER_FILES = (
    'models/mmarco-mMiniLMv2-L12-H384-v1/config.json',
    'models/mmarco-mMiniLMv2-L12-H384-v1/tokenizer.json',
    'models/mmarco-mMiniLMv2-L12-H384-v1/onnx/model_quint8_avx2.onnx',
)

INPUT_SCHEMA = {
    'type':'object', 'required':['query'], 'additionalProperties':False,
    'properties':{
        'query':{'type':'string','minLength':1,'description':'中文或英文检索问题，原样传入本地检索器。'},
        'top_k':{'type':'integer','minimum':1,'maximum':20,'default':5},
        'language':{'type':['string','null'],'enum':[None,'zh','en'],'default':None,
                    'description':'文献语言筛选，null同时检索中英文。'},
        'paper_id':{'type':['string','null'],'minLength':1,'default':None},
        'mode':{'type':'string','enum':['rerank','dense'],'default':'rerank',
                'description':'rerank按本地相关性重排序，dense严格按余弦相似度降序。'},
    },
}


def validate_payload(payload: dict) -> dict:
    if not isinstance(payload,dict) or set(payload)-set(INPUT_SCHEMA['properties']):
        raise ValueError('输入必须为对象，且仅包含query/top_k/language/paper_id/mode')
    query=payload.get('query')
    top_k=payload.get('top_k',5)
    language=payload.get('language')
    paper_id=payload.get('paper_id')
    mode=payload.get('mode','rerank')
    if not isinstance(query,str) or not query.strip():
        raise ValueError('query必须为非空字符串')
    if type(top_k) is not int or not 1<=top_k<=20:
        raise ValueError('top_k必须为1到20的整数')
    if language not in (None,'zh','en'):
        raise ValueError('language只能为null、zh或en')
    if paper_id is not None and (not isinstance(paper_id,str) or not paper_id.strip()):
        raise ValueError('paper_id必须为非空字符串或null')
    if mode not in ('rerank','dense'):
        raise ValueError('mode只能为rerank或dense')
    return dict(query=query,top_k=top_k,language=language,paper_id=paper_id,mode=mode)


def _settings() -> dict:
    path=SKILL_DIR/'connection.local.json'
    return json.loads(path.read_text(encoding='utf-8')) if path.is_file() else {}


def is_lfs_pointer(path: Path) -> bool:
    try:
        if not path.is_file() or path.stat().st_size > 1024:
            return False
        with path.open('rb') as handle:
            return handle.read(len(LFS_POINTER_PREFIX)) == LFS_POINTER_PREFIX
    except OSError:
        return False


def runtime_issues(root: Path, mode: str = 'rerank') -> list[str]:
    required = list(REQUIRED_RUNTIME_FILES)
    if mode == 'rerank':
        required.extend(RERANKER_FILES)
    missing, pointers = [], []
    for relative in required:
        path = root / relative
        if not path.is_file():
            missing.append(relative)
        elif is_lfs_pointer(path):
            pointers.append(relative)
    issues = []
    if missing:
        issues.append('缺少文件：' + '、'.join(missing))
    if pointers:
        issues.append('仍为 Git LFS 指针：' + '、'.join(pointers))
    return issues


def validate_runtime(root: Path, mode: str = 'rerank') -> None:
    issues = runtime_issues(root, mode)
    if not issues:
        return
    raise FileNotFoundError(
        '语义检索运行资源未就绪（' + '；'.join(issues) + '）。'
        '请在仓库根目录运行 git lfs install 和 git lfs pull 下载实体文件，'
        '或通过 ALLOY_LITERATURE_ROOT 指向完整的运行目录。'
    )


def resolve_library() -> Path:
    settings=_settings()
    configured=os.environ.get('ALLOY_LITERATURE_ROOT') or settings.get('library_root')
    if configured:
        root=Path(configured).expanduser()
        if not root.is_absolute():
            root=SKILL_DIR/root
        root=root.resolve()
        if not (root/'semantic_db/skill_api.py').is_file() or not (root/'data/alloy_literature.sqlite').is_file():
            raise FileNotFoundError('ALLOY_LITERATURE_ROOT/library_root未指向完整语义库项目')
        return root
    # This distribution carries all retrieval resources in one portable folder.
    bundled=SKILL_DIR/'runtime'
    if bundled.is_dir():
        if not (bundled/'semantic_db/skill_api.py').is_file() or not (bundled/'data/alloy_literature.sqlite').is_file():
            raise FileNotFoundError('skill内runtime资源不完整；请完整获取文件夹并运行git lfs pull')
        return bundled.resolve()
    # Keep compatibility with earlier lightweight skill distributions.
    for parent in SKILL_DIR.parents:
        for root in (parent,parent/'alloy-literature-semantic-db'):
            if (root/'semantic_db/skill_api.py').is_file() and (root/'data/alloy_literature.sqlite').is_file():
                return root.resolve()
    raise FileNotFoundError('未找到skill内runtime；完整获取文件夹，或设置ALLOY_LITERATURE_ROOT为语义库项目目录')


def _python(root: Path) -> Path:
    configured=os.environ.get('ALLOY_LITERATURE_PYTHON') or _settings().get('python')
    if configured:
        path=Path(configured).expanduser().absolute()
        if not path.is_file():
            raise FileNotFoundError('ALLOY_LITERATURE_PYTHON/python指定的解释器不存在')
        return path
    relative = '.venv/Scripts/python.exe' if os.name == 'nt' else '.venv/bin/python'
    path = root / relative
    if os.name != 'nt' and not path.is_file():
        # A shared checkout can keep its Windows environment alongside POSIX.
        path = root / '.venv/posix/bin/python'
    # Keep the virtualenv launcher path so Python can find its pyvenv.cfg.
    return path if path.is_file() else Path(sys.executable)


def error_result(exc: Exception) -> dict:
    return {'schema_version':'1.0','status':'error','skill_id':SKILL_ID,
            'data':{},'evidence':[],'warnings':[],
            'error':{'code':type(exc).__name__,'message':str(exc)}}


def run_local(payload: dict,root: Path) -> dict:
    request=validate_payload(payload)
    # Load only the user's configured local backend; no remote model service.
    existing=sys.modules.get('semantic_db')
    if existing and Path(existing.__file__).resolve().parent.parent!=root:
        raise RuntimeError('当前进程已加载另一套semantic_db，请使用语义库独立Python环境')
    if str(root) not in sys.path:
        sys.path.insert(0,str(root))
    with redirect_stdout(io.StringIO()):
        api=importlib.import_module('semantic_db.skill_api')
        return api.search(**request)


def search_alloy_literature(query: str, top_k: int = 5, language: str | None = None,
                            paper_id: str | None = None, mode: str = 'rerank') -> dict:
    """Retrieve ranked original literature passages and scores, without answering.

    Args:
        query: Chinese or English literature search question.
        top_k: Maximum evidence count, from 1 to 20.
        language: Optional document language zh or en; None searches both.
        paper_id: Optional paper identifier such as P006.
        mode: rerank for relevance ranking; dense for strict cosine ordering.
    """
    try:
        payload=validate_payload(dict(query=query,top_k=top_k,language=language,paper_id=paper_id,mode=mode))
        root=resolve_library()
        validate_runtime(root,payload['mode'])
        executable=_python(root)
        env=dict(os.environ,ALLOY_LITERATURE_ROOT=str(root),PYTHONIOENCODING='utf-8')
        command=[str(executable),'-B','-X','utf8',str(SKILL_DIR/'scripts/search.py'),'--worker']
        result=subprocess.run(command,input=json.dumps(payload,ensure_ascii=False),
                              text=True,encoding='utf-8',capture_output=True,timeout=WORKER_TIMEOUT_SECONDS,env=env)
        try:
            output=json.loads(result.stdout)
        except json.JSONDecodeError as exc:
            raise RuntimeError('检索进程未返回合法JSON；检查本地Python依赖与模型文件') from exc
        if not isinstance(output,dict) or output.get('skill_id')!=SKILL_ID:
            raise RuntimeError('检索进程返回了不匹配的Skill响应')
        if result.returncode and output.get('status')!='error':
            raise RuntimeError('检索进程异常退出')
        return output
    except subprocess.TimeoutExpired:
        return error_result(TimeoutError(f'语义检索超过 {WORKER_TIMEOUT_SECONDS} 秒，已停止检索进程'))
    except (ValueError,FileNotFoundError,RuntimeError,ImportError,OSError,subprocess.SubprocessError) as exc:
        return error_result(exc)


def get_tools() -> list:
    return [search_alloy_literature]


TOOL_SPECS = [{'name':'search_alloy_literature',
               'description':'只读检索本地中英文铝合金文献，返回按分数降序的原文证据、分数和出处；分析整合由调用LLM完成。',
               'parameters':INPUT_SCHEMA}]


async def handle(payload: dict) -> dict:
    """Optional alloy-agent Registry adapter; never invokes its LLM backend."""
    if not isinstance(payload,dict):
        raise ValueError('payload必须为对象')
    allowed=set(INPUT_SCHEMA['properties'])|{'message','scenario','goals','round','previous'}
    if set(payload)-allowed:
        raise ValueError('包含不支持的输入字段')
    request={key:payload[key] for key in INPUT_SCHEMA['properties'] if key in payload}
    if 'query' not in request:
        request['query']=payload.get('message')
    request=validate_payload(request)
    result=await asyncio.to_thread(search_alloy_literature,**request)
    # The host workflow catches exceptions, but treats returned error JSON as
    # a completed stage. Keep JSON errors for tools/CLI and fail this adapter.
    if result.get('status')=='error':
        error=result.get('error',{})
        raise RuntimeError(f"检索失败 [{error.get('code','Error')}]: {error.get('message','未知错误')}")
    return result
