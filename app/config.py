import os
from pathlib import Path
from dotenv import load_dotenv
ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / '.env')
# 论文库随 Skill 包分发；默认值 "./paper_library" 相对进程工作目录解析会指向不存在的目录。
os.environ.setdefault('PAPER_LIBRARY_DIR', str(ROOT / 'skills' / 'materials_kg_skill' / 'paper_library'))
MODE = os.getenv('AGENT_MODE', 'demo')
MODEL = os.getenv('MODEL', 'gemini-2.5-flash')
DB = Path(os.getenv('DATABASE_PATH', str(ROOT / 'data/app.db')))
TIMEOUT = float(os.getenv('MODEL_TIMEOUT_SECONDS', '90'))
# Skill 超时与模型超时解耦：单个 Skill 超时只挂起当前运行，不中断会话。
SKILL_TIMEOUT = float(os.getenv('SKILL_TIMEOUT_SECONDS', '90'))
SKILL_SUSPEND_GRACE = float(os.getenv('SKILL_SUSPEND_GRACE_SECONDS', '2'))

from dataclasses import dataclass
from dotenv import dotenv_values, set_key
import tempfile

@dataclass(frozen=True)
class ModelSettings:
    base_url: str = ''
    api_key: str = ''
    model_name: str = ''

_values = dotenv_values(ROOT / '.env')
model_settings = ModelSettings(
    _values.get('MODEL_BASE_URL') or os.getenv('MODEL_BASE_URL', ''),
    _values.get('MODEL_API_KEY') or os.getenv('MODEL_API_KEY', ''),
    _values.get('MODEL_NAME') or os.getenv('MODEL_NAME', ''),
)

def save_model_settings(settings):
    """先原子替换配置文件，再发布不可变的运行时配置快照。"""
    global model_settings
    path = ROOT / '.env'
    fd, name = tempfile.mkstemp(prefix='.env-', dir=ROOT)
    os.close(fd)
    temp = Path(name)
    try:
        temp.write_text(path.read_text(encoding='utf-8') if path.exists() else '', encoding='utf-8')
        for key, value in {'MODEL_BASE_URL': settings.base_url, 'MODEL_API_KEY': settings.api_key,
                           'MODEL_NAME': settings.model_name, 'AGENT_MODE': 'openai'}.items():
            set_key(str(temp), key, value)
        os.chmod(temp, 0o600)
        os.replace(temp, path)
    finally:
        temp.unlink(missing_ok=True)
    model_settings = settings

def active_mode():
    return 'openai' if model_settings.base_url and model_settings.model_name else MODE


def sync_skill_model_settings():
    """Publish the host model settings to the Skill without editing Skill files."""
    settings = model_settings
    from skills.materials_kg_skill import config as kg_config

    values = {
        "MODEL_BASE_URL": settings.base_url,
        "MODEL_API_KEY": settings.api_key,
        "MODEL_NAME": settings.model_name,
        "LLM_BASE_URL": settings.base_url,
        "LLM_API_KEY": settings.api_key,
        "LLM_MODEL": settings.model_name,
    }
    changed = any(os.environ.get(key, "") != value for key, value in values.items())
    for key, value in values.items():
        if value:
            os.environ[key] = value
    if changed:
        # The Skill intentionally caches its client.  Reset only that cache when
        # the host model configuration changes; keep the Neo4j driver alive.
        kg_config._llm_client = None
    return kg_config.get_settings(refresh=True)
