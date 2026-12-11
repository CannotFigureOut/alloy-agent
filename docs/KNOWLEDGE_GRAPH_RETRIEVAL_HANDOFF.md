# 知识图谱与智能检索交接说明

## 已接入功能

- 智能检索：dense / rerank、语言与 Paper ID 筛选、证据原文、引用信息、Markdown/PDF 打开、JSON 导出。
- 知识图谱：Neo4j 图谱查看、节点/文献/关系筛选、节点详情、JSON 导出、图谱问答。
- 文献处理：PDF/Markdown/TXT 解析、Markdown 校对、论文库管理、原生建图、GraphRAG 可选入口。
- 维护：Neo4j 索引创建、语义文献库预览与增量同步、运行状态检查。

## 本地启动

1. 复制 `.env.example` 为 `.env`。
2. 在网页“模型设置”填写 OpenAI 兼容的 Base URL、API Key 和模型名。
3. 在 `.env` 填写 Neo4j 的 `NEO4J_URI`、`NEO4J_USER`、`NEO4J_PASSWORD`。
4. 执行 `run.ps1`，或在已有环境中执行 `start-server.cmd`。
5. 打开 http://127.0.0.1:8000/。

## 依赖

核心知识图谱与 PDF 解析依赖已写入 `pyproject.toml`。GraphRAG 是可选功能，可用：

`uv sync --extra graphrag`

GraphRAG 还需要一个兼容 OpenAI Embeddings 的服务，通过 `EMBEDDING_BASE_URL` 和 `EMBEDDING_MODEL` 配置。DeepSeek 对话 API 不能直接替代 embeddings 服务。

外部 pdf2md Skill 通过 `PDF2MD_SKILL_DIR` 指向本地克隆目录；扫描 PDF 的 OCR 还需要该 Skill 所要求的 Ark API Key。

## 当前边界

- 全局图谱数据较多时会出现“毛线团”；后续建议默认加载局部子图，并增加一跳/两跳展开。
- “保存并构建图谱”会将全文分块并多次调用模型，长论文可能需要数分钟；后续建议改为后台任务并显示进度。
- 本地 `.env`、Neo4j 数据库、`paper_library/`、上传文献和运行日志不会提交。
- 智能检索仓库内部分原始 PDF 使用 Git LFS；PDF 未下载不影响 Markdown 语义检索。

## 验证

宿主测试命令：

`uv run --no-sync python -m pytest -q tests`

当前验证结果：28 passed。若直接运行整个仓库的 pytest，需要为智能检索 Skill 的独立 runtime 设置其测试路径；宿主测试与 Skill runtime 测试是两套环境。

## 主要宿主适配文件

- `app/workbench.py`：知识图谱和智能检索 Web API 适配层。
- `app/static/workbench.js`：工作台前端交互。
- `app/static/index.html`：智能检索与知识图谱工作台界面。
- `skills/materials_kg_skill/visualization.py`：Neo4j 图谱快照。
- `tests/test_workbench.py`：工作台接口测试。

## 安全说明

仓库只包含配置模板，不包含真实 API Key、Neo4j 密码或个人绝对路径。真实配置必须保存在被 Git 忽略的 `.env` 中。
