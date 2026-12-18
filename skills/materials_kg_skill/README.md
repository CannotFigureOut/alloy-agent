# materials_kg_skill

**材料文献智能解析与知识构建 Skill** —— 第 2 组 Agent 的可调用能力包（新能源汽车用铝合金方向）。

> 交付物是**一个文件夹**（代码 + `SKILL.md` + 可复现的成品数据），不是一个公网部署网站。
> `app.py` 是本地调试 / 汇报演示用的 Streamlit 工作台；Agent 真正调用的是 `pdf_parser.py`、`kg_builder.py`、`rag_query.py` 中暴露的函数。

```
PDF 文献 → Markdown（可人工校对） → LLM 抽取三元组 → Neo4j 知识图谱 → 多视角导航 + 聚合可视化 + 可溯源 RAG 问答
```

每条 `Knowledge` 都通过 `REPORTS` 关系回溯到 `Literature` 节点，并保存原文证据句 `evidence`，因此从任一性能数值都能查到“哪篇文献、哪句话”。

此外，文献节点保存 `perspectives`（切入视角）和 `directions`（研究方向）标签，支持按“宏观视角 → 细分方向 → 多篇文献聚合图谱”下钻查看。

---

## ⚡ 组员快速复现说明（必读）

> 作者已经完成约 250 篇文献的解析与抽取，成品图谱约 **101,302 个节点、254,354 条关系**。
> **组员不需要重新上传 100 多篇文献，也不需要等 24 小时重新调用大模型。**
> 只需导入已打包好的种子图谱即可恢复一致结果。

### 1. 准备本地 Neo4j 3.5

任选一种：

- **推荐**：使用作者私发的 `materials_demo_pack.zip`，解压后双击 `启动Neo4j.bat`，保持窗口开启；浏览器可访问 `http://localhost:7474`。
- 或自行启动 Neo4j 3.5：在 Neo4j 的 `bin` 目录运行 `neo4j console`。

> 本项目本地 Neo4j 可处于免密模式（`dbms.security.auth_enabled=false`）。
> 但 `config.py` 要求 `.env` 中 `NEO4J_PASSWORD` 非空，因此免密时请填任意非空占位值，例如 `neo4j`。

### 2. 配置 `.env`

在 `materials_kg_skill` 目录下：

1. 复制 `.env.example` 为 `.env`。
2. 填写**你自己的** API Key 和本地 Neo4j 密码/占位值：

```env
# 大模型接口（示例：并行智算云）
LLM_BASE_URL=https://llmapi.paratera.com/v1
LLM_MODEL=DeepSeek-V4.1-Flash
LLM_API_KEY=sk-你自己的密钥

# 本地 Neo4j
NEO4J_URI=bolt://localhost:7687
NEO4J_USER=neo4j
NEO4J_PASSWORD=neo4j
```

若使用 DeepSeek 官方接口，可改为：

```env
LLM_BASE_URL=https://api.deepseek.com
LLM_MODEL=deepseek-chat
LLM_API_KEY=sk-你的密钥
```

> ⚠️ 不要把真实 `.env` 上传 GitHub。

### 3. 安装依赖

在项目目录打开命令行（确保已激活虚拟环境），执行：

```bash
python -m pip install -r requirements.txt
```

> 若你重命名过项目文件夹，旧的 `pip.exe` / `streamlit.exe` 可能失效，请始终使用 `python -m pip`、`python -m streamlit`，不要直接敲裸命令。

### 4. 一键恢复作者的图谱成品

```bash
python import_seed_graph.py --clear
```

它会：

- 清空当前 Neo4j 数据库；
- 读取 `seed_data/graph_seed.json.gz`；
- 批量导入 `Literature / Knowledge / Material / Property / Value / Process` 节点及关系；
- 补建索引和约束。

看到 `种子图谱导入完成` 即成功（约 101,302 节点、254,354 关系）。
程序退出时可能出现 `Exception ignored ... Python is likely shutting down`，这是驱动退出清理提示，**不影响数据**。

### 5. 启动网页工作台

```bash
python -m streamlit run app.py
```

或直接双击 `run_demo.bat`。
浏览器打开 `http://localhost:8501`，即可看到与作者一致的：

- 论文库
- 多视角领域知识导航
- 聚合知识图谱
- RAG 问答（生成答案需要你自己的 API Key）

---

## 一、目录结构

| 文件 / 目录 | 用途 | 是否交给 Agent / 上传 GitHub |
|---|---|---|
| `SKILL.md` | Agent 读取的能力说明书（能力 / 触发条件 / 函数接口 / 本体 / 配置） | ✅ 核心 |
| `pdf_parser.py` | PDF → Markdown（三级后端 + 三线表重建 + 图片导出 + 页码清理）+ 论文库管理 | ✅ |
| `kg_builder.py` | 本体定义、分块、LLM 抽取、多视角标签、幂等写入 Neo4j、GraphRAG 可选后端 | ✅ |
| `rag_query.py` | 图谱召回、子图展开、上下文拼装、带来源的 RAG 问答 | ✅ |
| `config.py` | 环境变量与共享连接（Neo4j driver / LLM 客户端） | ✅ |
| `__init__.py` | `get_tools()` / `TOOL_SPECS`，供框架自动注册工具 | ✅ |
| `export_seed_graph.py` | 从本地 Neo4j 导出 `seed_data/graph_seed.json.gz` | ✅ 维护用 |
| `import_seed_graph.py` | 导入 `seed_data/graph_seed.json.gz`，恢复作者图谱成品 | ✅ 复现用 |
| `seed_data/graph_seed.json.gz` | 压缩后的成品图谱（约 8.9 MB） | ✅ |
| `paper_library/` | 已解析的论文 Markdown 与真实引用图片 `*_assets/` | ✅ |
| `requirements.txt` | 依赖清单 | ✅ |
| `app.py` | Streamlit 本地工作台（上传解析 / 论文库 / 图谱问答） | ✅ 本地演示 |
| `run_demo.bat` | Windows 一键安装依赖并启动工作台 | ✅ |
| `.env.example` | 配置模板（复制为 `.env` 后填写，不要提交真实密钥） | ✅ |
| `.gitignore` | 排除密钥、虚拟环境、临时批处理文件 | ✅ |
| `examples/demo.py` | 离线全链路自测：不连 Neo4j / 不调 LLM / 不依赖真实 PDF | 参考 |
| `examples/check_parsing.py` | 现场合成三线表 PDF，验证表格还原、图片导出、页码清理 | 参考 |
| `README.md` | 本文件 | ✅ |
| `.venv/`、`.venv-mineru/`、`.env` | 本地环境与真实密钥 | ❌ 严禁上传 |
| `.workbuddy/`、`__pycache__/`、`lib/`、`temp_mineru_*` | 本地缓存/临时文件 | ❌ 严禁上传 |
| `_batch_ingest*`、`_watchdog*`、`_state_backup.json`、`_en_state.json`、`_test_parse.py`、`_conn_test.py` | 作者本地批处理与临时状态 | ❌ 严禁上传 |

---

## 二、环境准备

| 工具 | 用途 | 备注 |
|---|---|---|
| Python 3.10+ | 运行代码 | 已验证 3.10–3.13/3.15；不要用 3.7，否则 `neo4j-graphrag` 等装不上 |
| Neo4j 3.5.x | 本地图数据库 | 本项目 Cypher 已适配 Neo4j 3.5（无 `IF NOT EXISTS`、无 `datetime()`） |
| Git（可选） | 上传 GitHub | 网页上传可不用 |

### 虚拟环境与安装

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows
python -m pip install -r requirements.txt
```

`requirements.txt` 至少包含：

```text
streamlit
neo4j
neo4j-graphrag
pymupdf
python-dotenv
openai
pandas
pyvis
```

> 若文件夹重命名过，请使用 `python -m pip`、`python -m streamlit`，避免 `.venv\Scripts\*.exe` 中记录的旧路径失效。

### `.env` 配置说明

- `NEO4J_URI`：默认 `bolt://localhost:7687`
- `NEO4J_USER`：默认 `neo4j`
- `NEO4J_PASSWORD`：必须非空；若 Neo4j 免密，填任意占位值（如 `neo4j`）
- `LLM_API_KEY`、`LLM_BASE_URL`、`LLM_MODEL`：填自己的 OpenAI 兼容接口
- 核心抽取与问答**不依赖 embedding**；只有可选 `build_from_pdf_graphrag()` 才需要 embedding

---

## 三、快速使用

### 1. 组员复现成品图谱（无需重跑文献）

```bash
python import_seed_graph.py --clear
```

### 2. 作者更新/重新导出种子图谱

当你新增文献、重新抽取完，想更新给组员时：

```bash
python export_seed_graph.py
```

会生成/覆盖：

```text
seed_data/graph_seed.json.gz
```

说明：

- 脚本内置纯 Python 读取 `.env`，不依赖 `python-dotenv`；
- 保留 `perspectives`、`directions` 列表属性；
- 输出 gzip 压缩 JSON，避免 GitHub 100MB 单文件限制。

### 3. 本地工作台（汇报演示）

```bash
python -m streamlit run app.py
```

或双击 `run_demo.bat`。三个 Tab：

- **上传解析**：上传 PDF → 解析 → 人工校对 Markdown → 确认入库并构建知识图谱
- **论文库**：查看/下载已入库 Markdown 与图片
- **知识图谱 & 问答**：
  - 图谱统计
  - 多视角领域知识导航：Step1 视角 → Step2 方向 → Step3 多选文献 → 绘制聚合知识图谱
  - RAG 问答（显示答案、文献来源、检索上下文）

### 4. Python 调用（Agent 集成方式）

```python
from pdf_parser import parse_pdf_to_markdown
from kg_builder import build_knowledge_graph
from rag_query import rag_query

md = parse_pdf_to_markdown("papers/6082_t6.pdf", language="auto")
stats = build_knowledge_graph(
    md,
    paper_id="6082_t6",
    paper_title="6082 铝合金 T6 时效组织与性能",
)
print(stats)

answer = rag_query("6082 铝合金 T6 时效后的抗拉强度是多少？")
print(answer["answer"])
for src in answer["sources"]:
    print(src["index"], src["title"], src["paper_id"])
```

若宿主框架需要自动发现工具：

```python
from materials_kg_skill import get_tools, TOOL_SPECS
for fn in get_tools():
    framework.register(fn)
```

> 目录名 `materials_kg_skill` 使用下划线，可直接作为 Python 包名。
> 若你在其他地方仍使用带连字符的目录名，可把本目录加入 `sys.path` 后直接 `import pdf_parser / kg_builder / rag_query`。

### 5. 离线验证（无需数据库 / 无需 API Key）

```bash
python examples/demo.py
python examples/check_parsing.py
```

---

## 四、多视角领域导航与聚合图谱

### 数据层

`kg_builder.py` 在抽取时让大模型同时输出：

- `perspectives`：切入视角，例如 `组分设计`、`工艺设计`、`性能表征`
- `directions`：细分方向，例如 `微合金化`、`T6时效`、`挤压成型`、`强韧化机制`

写入 `Literature` 节点：

```cypher
MERGE (l:Literature {paper_id: $paper_id})
SET l.title = $title,
    l.perspectives = $perspectives,
    l.directions = $directions
```

> 为避免大模型自由发挥导致标签过多，Prompt 中使用了受控词表约束。后续如需扩展方向，请修改 `kg_builder.py` 的 `EXTRACTION_SYSTEM_PROMPT`，并重新抽取或手工补标签。

### 展示层

`app.py` 的“多视角领域知识导航”实现：

1. Step 1：查询所有 `perspectives`
2. Step 2：按所选视角查询 `directions`
3. Step 3：按所选方向查询文献，支持多选
4. 点击“绘制聚合知识图谱”，把多篇文献的节点和关系聚合在一张 pyvis 图中

聚合图做了以下优化：

- 白底黑字学术风格
- 自定义配色：文献红、材料绿、工艺蓝、性能紫、数值黄、知识珊瑚粉
- `UNION` 查询多层关系：文献→知识→材料/性能，以及材料→工艺、性能→数值
- 节点只显示短标签，鼠标悬浮显示完整内容
- 隐藏边上的长英文标签，仅悬浮显示关系类型
- 使用力导向布局，让节点自动散开
- 支持单选/多选文献；若选择过多仍拥挤，可减少勾选篇数或限制 `LIMIT`

---

## 五、Neo4j 3.5 兼容说明

本项目针对本地 **Neo4j 3.5.x** 做了兼容处理：

1. 不用 `CREATE FULLTEXT INDEX ... IF NOT EXISTS`，改用：
   ```cypher
   CALL db.index.fulltext.createNodeIndex(...)
   ```
2. 不用 `datetime()`，避免 3.5 不识别函数
3. `CYPHER_PROCESS` 中 `UNWIND` 之间使用 `WITH` 分隔：
   ```cypher
   UNWIND r.materials AS mat
   MERGE (m:Material {name: mat})
   WITH r, m
   UNWIND r.processes AS pr
   MERGE (proc:Process {name: pr})
   MERGE (m)-[:PROCESSED_BY]->(proc)
   ```
4. 约束使用旧语法：
   ```cypher
   CREATE CONSTRAINT ON (k:Knowledge) ASSERT k.uid IS UNIQUE
   CREATE CONSTRAINT ON (l:Literature) ASSERT l.paper_id IS UNIQUE
   ```

---

## 六、知识图谱本体

**节点**：

- `Literature`：`paper_id`, `title`, `source_file`, `perspectives`, `directions`
- `Knowledge`：`uid`, `statement`, `evidence`, `paper_id`, `chunk_id`
- `Material`：`name`
- `Property`：`name`
- `Value`：`name`
- `Process`：`name`

**关系**：

```cypher
(Literature)-[:REPORTS]->(Knowledge)
(Knowledge)-[:ABOUT_MATERIAL]->(Material)
(Knowledge)-[:HAS_PROPERTY]->(Property)
(Property)-[:HAS_VALUE]->(Value)
(Material)-[:PROCESSED_BY]->(Process)
```

`uid` 由 `paper_id + chunk_index + item_index + statement` 的 SHA1 生成；所有写入使用 `MERGE`，重复入库不会产生重复节点。

在 Neo4j Browser 查看示例：

```cypher
MATCH (l:Literature)-[:REPORTS]->(k:Knowledge)-[:HAS_PROPERTY]->(p:Property)-[:HAS_VALUE]->(v:Value)
RETURN l, k, p, v LIMIT 50;
```

查看多视角标签：

```cypher
MATCH (l:Literature)
RETURN l.paper_id, l.title, l.perspectives, l.directions
LIMIT 20;
```

---

## 七、PDF 解析后端（表格与图片）

三级后端，`PDF_BACKEND=auto` 自动降级：

| 后端 | 依赖 | 能力 |
|---|---|---|
| A `pdf2md_skill` | `PDF2MD_SKILL_DIR` | 公式 LaTeX、双栏排序、扫描页 OCR、图片导出 |
| B `pymupdf4llm` | `pip install pymupdf4llm` | 官方方案：`write_images` + `table_strategy` + 页眉页脚过滤 |
| C `pymupdf_enhanced` | 仅 `pymupdf` | 多策略表格、三线表重建、图片导出、bbox 阅读顺序、页码清理 |

> 注：MinerU 在本机环境中因权限/服务架构问题不稳定，已不作为默认主链路；需要更高质量扫描件/跨页表时，可另行安装 MinerU / Docling / Marker，输出 Markdown 后用 `save_paper()` 入库即可，不影响本 Skill 代码。

---

## 八、上传 GitHub 清单（非常重要）

### ✅ 必须上传

- 所有核心 `.py` 文件
- `README.md`、`SKILL.md`
- `requirements.txt`
- `.env.example`
- `.gitignore`
- `run_demo.bat`
- `export_seed_graph.py`
- `import_seed_graph.py`
- `seed_data/graph_seed.json.gz`
- `paper_library/`（清理后的 `.md` 和真实引用图片）
- `examples/`（如无敏感信息）

### ❌ 严禁上传

- `.env`（含真实 API Key）
- `.venv/`
- `.venv-mineru/`
- `.workbuddy/`
- `__pycache__/`
- `lib/`
- `temp_mineru_*`
- `_batch_ingest*`
- `_watchdog*`
- `_state_backup.json`
- `_en_state.json`
- `_test_parse.py`
- `_conn_test.py`
- 任何 `test*` 开头的测试文献及其 `_assets`

### `.gitignore` 推荐内容

```gitignore
.env
.venv/
.venv-mineru/
venv/
__pycache__/
*.py[cod]
.workbuddy/
.streamlit/
_batch_ingest*
_watchdog*
_state_backup.json
_en_state.json
_test_parse.py
_conn_test.py
temp_mineru_*
*.log
.DS_Store
lib/
```

注意：**不要忽略** `paper_library/` 和 `seed_data/`，否则组员拉不到成品数据。

### 推送命令

如果 `materials_kg_skill` 已复制到组长仓库的 `skills/materials_kg_skill`：

```bash
git pull origin main
git status
git add .
git commit -m "feat: 添加论文库、压缩种子图谱与复现脚本"
git push origin main
```

若 `paper_library` 或 `seed_data` 被忽略，可强制添加：

```bash
git add -f skills/materials_kg_skill/seed_data
git add -f skills/materials_kg_skill/paper_library
```

---

## 九、常见问题

**Q：为什么不用重新上传 250 篇文献？**
作者已完成解析与抽取，并把图谱导出为 `seed_data/graph_seed.json.gz`。组员运行 `python import_seed_graph.py --clear` 即可恢复节点和关系，不需要再等 24 小时。

**Q：Neo4j 没有密码怎么办？**
本地若 `dbms.security.auth_enabled=false`，连接时不需要真密码，但 `.env` 里 `NEO4J_PASSWORD` 必须非空以通过 `config.py` 检查。填 `neo4j` 等占位值即可。

**Q：`.env` 可以上传吗？**
绝对不可以。只上传 `.env.example`，组员自己复制并填写自己的 Key / 密码。

**Q：直接运行 `python export_seed_graph.py` 报 Neo4j 未配置？**
脚本已内置纯 Python 读取 `.env`，不需要 `dotenv`。请确认：

1. `.env` 在 `materials_kg_skill` 根目录；
2. `NEO4J_PASSWORD` 非空；
3. 已激活 `.venv` 并安装 `neo4j`；
4. Neo4j 已启动，7687 端口可连。

**Q：导入后出现 `ImportError: sys.meta_path is None, Python is likely shutting down`？**
这是驱动退出清理提示，不影响已提交的数据。可在 `import_seed_graph.py` 末尾加 `close_resources()` 消除。

**Q：多视角下拉框里某个方向只有一篇文献？**
这是大模型按语义精准打标的结果，不是 bug。可切换其他视角/方向，或扩大 Prompt 中受控词表并重新抽取；也可上传更多文献增加覆盖。

**Q：聚合图太乱/球堆一起？**
已改为力导向布局 + 白底学术风 + 隐藏边上长标签 + 节点短标签。若仍拥挤：

- 减少 Step3 勾选的文献数量；
- 或调小/调大 `render_subgraph` 中 `LIMIT`；
- 或只按单个方向选 1–2 篇核心文献演示。

**Q：表格压扁 / 图片没出来？**
确认 `PDF_WRITE_IMAGES=true`，重新解析；三线表可把表格策略改为 `text`。运行 `python examples/check_parsing.py` 可自检。

**Q：检索不到知识？**
确认已运行 `ensure_indexes()`（`build_knowledge_graph` 默认会做），并在 Neo4j 中有数据（可运行 `MATCH (n) RETURN count(n)` 检查）。RAG 生成答案还需要 `.env` 中有效 `LLM_API_KEY`。

---

## 十、交付清单对照

| 要求 | 本仓库 |
|---|---|
| `SKILL.md` | ✅ 能力 / 触发条件 / 函数签名 / 本体 / 配置 / 集成方式 |
| `pdf_parser.py` | ✅ 三级解析后端 + 表格 + 图片 + 页码清理 + 论文库 |
| `kg_builder.py` | ✅ 本体 + 抽取 + 多视角标签 + 幂等写入 + GraphRAG 可选后端 |
| `rag_query.py` | ✅ 全文索引 / `CONTAINS` 双路召回 + 带来源答案 |
| `app.py` | ✅ 三 Tab + 多视角导航 + 聚合图谱 + RAG 问答 |
| `seed_data/graph_seed.json.gz` | ✅ 250 篇文献成品图谱，约 8.9 MB |
| `paper_library/` | ✅ 成品 Markdown 与图片 |
| `import_seed_graph.py` / `export_seed_graph.py` | ✅ 种子数据导入/导出 |
| `run_demo.bat` | ✅ 一键启动 |
| `requirements.txt` | ✅ 依赖清单 |
| `README.md` | ✅ 本文件 |
| 额外 | `config.py`、`__init__.py`（get_tools / TOOL_SPECS）、`.env.example`、`.gitignore`、`examples/demo.py`、`examples/check_parsing.py` |

---

## 十一、接入 alloy-agent 与现有语义文献库

主程序通过本目录的 `manifest.json` 和 `integration.py` 自动发现“材料知识图谱问答”，
不需要修改 `app/registry.py`、工作流、规划器或前端。知识图谱模型配置会优先读取
`LLM_*`，未设置时复用主程序网页保存的 `MODEL_API_KEY`、`MODEL_BASE_URL` 和
`MODEL_NAME`。

仅安装查询和 Markdown 建图所需的轻量依赖：

```bash
uv pip install --python .venv/Scripts/python.exe -r skills/materials_kg_skill/requirements-core.txt
```

Neo4j 启动并配置连接后，可先确认现有语义文献库：

```bash
python -m skills.materials_kg_skill.library_sync --dry-run --limit 5
```

再小批量建图验证（会调用已配置的大模型，产生 API 用量）：

```bash
python -m skills.materials_kg_skill.library_sync --limit 1 --fail-fast
```

确认抽取质量后去掉 `--limit`。同步器会在 `Literature` 节点保存 Markdown 的 SHA-256，
后续运行自动跳过未变化文献；只有需要全部重建时才使用 `--force`。Neo4j 数据库和
`.env` 都是本地/部署配置，不应提交到 Git。

### 共享仓库提交原则

本 Skill 应在独立功能分支提交。只暂存代码、清单、文档和测试，不要使用
`git add .`，也不要把 `.env`、Neo4j 数据目录、运行日志或本地生成的模型/数据库变化
混进提交。推送功能分支后通过 Pull Request 合并到 `main`。
