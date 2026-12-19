# 知识图谱与智能检索交接说明

## 已接入功能

- 智能检索：dense / rerank、语言与 Paper ID 筛选、证据原文、引用信息、Markdown/PDF 打开、JSON 导出。
- 知识图谱：Neo4j 图谱查看、节点/文献/关系筛选、节点详情、JSON 导出、图谱问答。
- 多视角知识导航：从独立 Streamlit 页面迁移到智能体图谱对话框，按视角 → 研究方向 → 文献逐级筛选，默认全选该方向文献并绘制聚合子图（Neo4j 未配置时返回 503 提示）。
- 文献处理：PDF/Markdown/TXT 解析、Markdown 校对、论文库管理、原生建图、GraphRAG 可选入口。
- 维护：Neo4j 索引创建、语义文献库预览与增量同步、运行状态检查。

## 本地启动

1. 复制 `.env.example` 为 `.env`。
2. 在网页“模型设置”填写 OpenAI 兼容的 Base URL、API Key 和模型名。
3. 在 `.env` 填写 Neo4j 的 `NEO4J_URI`、`NEO4J_USER`、`NEO4J_PASSWORD`。
4. 执行 `run.ps1`，或在已有环境中执行 `start-server.cmd`。
5. 打开 http://127.0.0.1:8000/。

## 依赖

核心知识图谱与 PDF 解析依赖已写入 `pyproject.toml`，并由 `uv.lock` 锁定：

| 用途 | 包 | 声明位置 |
|---|---|---|
| Neo4j 驱动（图谱读取、写入） | `neo4j>=5,<7` | `[project].dependencies`，`uv sync` 默认安装 |
| GraphRAG 建图（可选） | `neo4j-graphrag>=1,<2` | `[project.optional-dependencies].graphrag`，需 `uv sync --extra graphrag` |
| 测试 | `pytest>=9.2.0` | `[dependency-groups].dev`，`uv sync` 默认安装 |

注意：`uv` 只能安装 Python 驱动，**Neo4j 服务端本体不在 `uv.lock` 里**，需要单独安装并启动（Homebrew `neo4j` 公式、Neo4j Desktop 或 Docker 镜像），并确保 `NEO4J_URI` 指向的服务端口（默认 7687）可连通。

GraphRAG 还需要一个兼容 OpenAI Embeddings 的服务，通过 `EMBEDDING_BASE_URL` 和 `EMBEDDING_MODEL` 配置。DeepSeek 对话 API 不能直接替代 embeddings 服务。

外部 pdf2md Skill 通过 `PDF2MD_SKILL_DIR` 指向本地克隆目录；扫描 PDF 的 OCR 还需要该 Skill 所要求的 Ark API Key。

## 当前边界

- 全局图谱数据较多时会出现“毛线团”；可先用图谱对话框内的“多视角领域知识导航”按方向选择文献绘制聚合子图，后续仍可增加一跳/两跳展开。
- “保存并构建图谱”会将全文分块并多次调用模型，长论文可能需要数分钟；后续建议改为后台任务并显示进度。
- 本地 `.env`、Neo4j 数据库、`paper_library/`、上传文献和运行日志不会提交。
- 智能检索仓库内部分原始 PDF 使用 Git LFS；PDF 未下载不影响 Markdown 语义检索。

## 验证

宿主测试命令：

`uv run --no-sync python -m pytest -q tests`

当前验证结果：98 passed。若直接运行整个仓库的 pytest，需要为智能检索 Skill 的独立 runtime 设置其测试路径；宿主测试与 Skill runtime 测试是两套环境。

## 故障排查

界面「材料知识图谱工作台」显示不可用时，按返回的 503 文案区分原因：

| 文案 | 原因 | 处理 |
|---|---|---|
| 知识图谱缺少运行依赖 | 缺少 Python 包 | `uv sync --extra graphrag` |
| 知识图谱未配置 Neo4j 连接 | `NEO4J_PASSWORD` 为空 | 在 `.env` 填写 `NEO4J_URI` / `NEO4J_USER` / `NEO4J_PASSWORD` |
| 知识图谱暂时不可用，请确认 Neo4j 已启动 | 已配置但连不上服务 | 启动 Neo4j 服务，确认 7687 端口可连通 |

## 主要宿主适配文件

- `app/workbench.py`：知识图谱和智能检索 Web API 适配层。
- `app/static/workbench.js`：工作台前端交互。
- `app/static/index.html`：智能检索与知识图谱工作台界面。
- `skills/materials_kg_skill/visualization.py`：Neo4j 图谱快照与多视角导航子图读取接口。
- `tests/test_workbench.py`：工作台接口测试。

## 安全说明

仓库只包含配置模板，不包含真实 API Key、Neo4j 密码或个人绝对路径。真实配置必须保存在被 Git 忽略的 `.env` 中。
