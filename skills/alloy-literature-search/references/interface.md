# 安装与接口契约

本 skill 将检索运行资源封装在一个可复制的文件夹中，不依赖外部语义库项目。运行过程为本地编码、召回、可选重排序和原文证据输出；LLM 分析由宿主承接。

## 文件夹与安装

```text
skills/alloy-literature-search/
  SKILL.md
  manifest.json
  alloy_literature_search.py
  .gitattributes
  agents/
  scripts/search.py
  references/
  runtime/
    semantic_db/
    data/alloy_literature.sqlite
    models/paraphrase-multilingual-MiniLM-L12-v2/
    models/mmarco-mMiniLMv2-L12-H384-v1/
    sources/
    tests/
    requirements.lock.txt
    文献目录.html
```

当前快照含 154 篇文献、39,821 个原始分片向量，数量以实际数据库为准。`sources/` 保留 254 个原文文件；测试随包保留。包中不携带虚拟环境、旧维护脚本或实验报告。

从 [alloy-agent 仓库](https://github.com/CannotFigureOut/alloy-agent) clone 后，先在仓库根目录运行 `git lfs install` 和 `git lfs pull`，确保数据库、模型和原文是实体文件而非 LFS 指针。安装 Python 3.12、uv 和 Git LFS 后，从仓库根目录执行下列命令。

Windows PowerShell：

```powershell
git lfs install
git lfs pull
cd skills/alloy-literature-search
uv venv --python 3.12 runtime/.venv
uv pip install --python runtime/.venv/Scripts/python.exe -r runtime/requirements.lock.txt
.\runtime\.venv\Scripts\python.exe -B -X utf8 scripts/search.py --query "6082铝合金人工时效" --top-k 3
```

Linux/macOS：

```bash
git lfs install
git lfs pull
cd skills/alloy-literature-search
uv venv --python 3.12 runtime/.venv
uv pip install --python runtime/.venv/bin/python -r runtime/requirements.lock.txt
runtime/.venv/bin/python -B -X utf8 scripts/search.py --query "6082铝合金人工时效" --top-k 3
```

完成依赖安装后，以一次返回 `status="ok"` 且有可追溯证据的实际查询验证可用性。仓库包含模型文件或 manifest 标记为 `ready`，不表示新机器已安装环境或成功加载模型。

转移到另一宿主时，先完成 LFS 拉取，再整体复制 `alloy-literature-search/` 到目标 `skills/` 下并按目标机器重建 `runtime/.venv`；无需复制其他仓库。Git LFS 规则随 skill 文件夹内的 `.gitattributes` 一起移动。

## 资源定位与宿主环境

默认读取本目录的 `runtime/`。如需使用另一套完整资源，可设置 `ALLOY_LITERATURE_ROOT`，目标须同时包含 `semantic_db/skill_api.py`、`data/alloy_literature.sqlite`、`models/` 和对应原文。该变量显式覆盖随包 runtime。

```powershell
$env:ALLOY_LITERATURE_ROOT = 'C:\本地资源\alloy-runtime'
$env:ALLOY_LITERATURE_PYTHON = 'C:\本地资源\alloy-runtime\.venv\Scripts\python.exe'
```

也支持本 skill 下未提交的 `connection.local.json`：

```json
{"library_root":"C:/本地资源/alloy-runtime","python":"C:/本地资源/alloy-runtime/.venv/Scripts/python.exe"}
```

环境变量优先于该文件；未配置资源路径时使用随包 runtime。资源路径不属于 LLM 可指定的工具参数。普通安装不需要此配置。

解释器优先使用 `ALLOY_LITERATURE_PYTHON` 或本机配置，其次查找资源根目录的 `.venv/Scripts/python.exe`、`.venv/bin/python`，最后使用宿主当前 Python。宿主与检索解释器相同时在进程内运行；不同时通过无 shell 的 worker 子进程调用，宿主无需安装检索依赖。首次调用包含模型加载，宿主应为工具调用预留足够时间；worker 超时为 180 秒。

## 函数工具

把 skill 文件夹加入宿主 Python 路径，再注册工具：

```python
import sys
sys.path.insert(0, r"C:\项目\alloy-agent\skills\alloy-literature-search")
from alloy_literature_search import get_tools, TOOL_SPECS, search_alloy_literature

tools = get_tools()  # [search_alloy_literature]
result = search_alloy_literature(
    query="AA6063-T6电池托盘的高速搅拌摩擦焊参数",
    top_k=5, language=None, paper_id=None, mode="rerank")
```

唯一函数的参数为 `query/top_k/language/paper_id/mode`，约束见 `SKILL.md` 和 `INPUT_SCHEMA`。`TOOL_SPECS` 中每项含 `name`、`description` 和完整 `parameters` JSON Schema。需要 function-tool 外壳的宿主可使用：

```python
tool_definitions = [{"type": "function", "function": spec} for spec in TOOL_SPECS]
tool_handlers = {fn.__name__: fn for fn in get_tools()}
```

将实际返回的 JSON 交回宿主 LLM 的工具结果通道，由该 LLM 分析和整合。skill 不调用 LLM，也不需要宿主的 LLM 密钥。

## CLI 与错误

以下命令均从 skill 文件夹运行。Windows：

```powershell
.\runtime\.venv\Scripts\python.exe -B -X utf8 scripts/search.py --query "6082铝合金人工时效" --mode dense --language en
'{"query":"AA6063-T6电池托盘的高速搅拌摩擦焊参数","top_k":3}' | .\runtime\.venv\Scripts\python.exe -B -X utf8 scripts/search.py --input-json
```

Linux/macOS：

```bash
runtime/.venv/bin/python -B -X utf8 scripts/search.py --query "6082铝合金人工时效" --mode dense --language en
printf '%s' '{"query":"6082铝合金人工时效","top_k":3}' | runtime/.venv/bin/python -B -X utf8 scripts/search.py --input-json
```

脚本通过自身位置定位 skill，工作目录可不同；此时使用脚本和解释器的实际路径。有效调用的标准输出为一个 JSON 对象，成功退出码为 0，检索或输入处理失败为 2。失败响应含 `status="error"`、空 `data/evidence` 及 `error.code/message`；没有命中或筛选条件无交集时返回 `status="ok"` 和空 `evidence`。

## 输出

完整契约见 [output.schema.json](output.schema.json)。顶层含 `schema_version/status/skill_id/data/evidence/warnings`；错误时额外含 `error`。

| 字段 | 含义 |
|---|---|
| `data.ranking.order` | 恒为 `descending` |
| `data.ranking.primary_score_type` | `reranker_logit` 或 `cosine` |
| `evidence[].rank` | 从 1 开始的最终排名 |
| `evidence[].score` | 最终排序分数，按此字段降序排列 |
| `evidence[].similarity_score` | 原始锚点的余弦相似度 |
| `evidence[].rerank_score` | 重排序 logit；dense 模式为 null |
| `evidence[].text` | 未改写的原文或连续原文窗口 |
| `evidence[].source` | 原文及 PDF 路径、SHA-256、字符范围、MD 行号与 PDF 物理页码 |
| `evidence[].chunk_id` | 初始召回锚点分片 ID |
| `evidence[].supporting_chunk_ids` | 扩窗涉及的原分片 ID |
| `evidence[].metadata_status` | 题录核验状态 |
| `evidence[].quality_notes` | OCR、单位、数值冲突等原有质量说明 |

默认 `rerank` 模式按本地相关性重排序；其中 `similarity_score` 不一定随最终排名递减。明确要求严格余弦排序时用 `mode="dense"`。两类分数均不是概率或事实正确率。

`source.source_path` 和 `source.original_pdf_path` 的相对路径以资源根目录为基准，默认即本 skill 的 `runtime/`。字符范围是 Python Unicode 字符的零起点半开区间；MD 行号、PDF 物理页码从 1 开始。缺少可靠 PDF 映射时页码为 null。原文与质量说明应原样保留。

## alloy-agent 注册

宿主扫描 `skills/*/manifest.json`，读取 `SKILL.md`，通过 `skills.alloy-literature-search.alloy_literature_search:handle` 执行异步适配器。保持文件夹名称 `alloy-literature-search`，注册器使用 Python `importlib` 加载此入口。

`handle(payload)` 接受直接 `query`，也兼容 `message/scenario/goals/round/previous` 工作流外壳；仅在没有 `query` 时将 `message` 原样映射为查询。它不分析或重写历史。仍可显式提供 `top_k/language/paper_id/mode`。

底层返回 `status="error"` 时，`handle()` 抛出 `RuntimeError`，让宿主进入失败分支；成功的空证据响应不抛出该异常。直接函数与 CLI 保持错误 JSON 契约。宿主在 skill 执行后把检索结果交给阶段 LLM，这就是分析整合的承接位置。

文献导入、数据库重建、模型维护和运行资源更新在[语义库维护项目](https://github.com/ruanjl22/semantic-database)完成；本文件夹提供可分发的检索快照和调用接口。
