# 铝合金结构化数据库查询

用一个**查询规格**（`query`）而不是手写 SQL 来取数：本 Skill 负责把规格编译成正确 SQL，并在返回结果时附带样本量、逐条出处和口径告警。目标是**一次调用就拿到正确数值**。

## 触发

出现以下任一意图时使用：

- 问某个牌号/状态/文献的**性能数值**（抗拉强度、屈服强度、伸长率、硬度、抗压强度），包括最高、最低、平均、分几条、列几条、按状态/温度分组对比。
- 问**成分含量**（某元素在哪个材料里最高、某材料的成分、按元素筛选）。
- 问**工艺参数**（固溶/时效/均匀化/退火温度与时间、激光功率、扫描速度、层厚、搅拌转速、能量密度等），包括最常见取值、阈值筛选、计数。
- 问**多性能共现**（同一篇文献/同一样品同时报告了哪些性能）。

不要用它做：文献原文语义检索（用 `alloy-literature-search`）、相图/热力学计算、自由文本推断。

## 目标

1. 用 `query` 规格表达意图，让 SQL 由 Skill 生成 —— 避免视图选错（`v_性能` vs `v_性能_室温` vs `v_性能_高温`）、牌号匹配错（前缀 vs 同族）、温度口径混算。
2. 返回**数值 + 样本数 + 出处（文献编号 / 表格或页码 / 样品ID）**，可直接写进答案。
3. 结果为空时明确回答“数据库中没有该数据”，不得编造。

## 输入

优先顺序：`query`（推荐）> `question`（中文自然语言，本地规则路由）> `sql`（已写好的单条只读 SELECT，执行前有白名单校验）。

工作流透传的 `message` 在 `mode=auto` 时当作 `question` 使用；`max_rows` 控制最多返回行数（默认 200，上限 500，超出会截断并告警）。

### 1. 选择意图 `kind`

| 用户问的是 | `kind` | 必填 |
|---|---|---|
| 强度/塑性/硬度数值 | `property` | `property` |
| 元素含量 | `composition` | `element`（不写则列出该材料的成分明细） |
| 工艺参数取值/阈值/分布 | `process` | `parameter` |
| 一篇文献是否同时报告多种性能 | `cooccurrence` | `properties` |

### 2. 公共字段

| 字段 | 取值 | 说明 |
|---|---|---|
| `brand` / `brands` | `6082`、`AA7075`、`AlSi10Mg`…… | 字符串或数组 |
| `brand_match` | `prefix`(默认) / `family` / `exact` | `prefix` = `材料 LIKE '6082%'`；`family` = 同族（含 `AA6082`、`EN AW-6082`）；`exact` = 精确等于 |
| `state` / `states` | `T6`、`T4`、`挤压态`、`铸态`、`O`…… | 数组可用 |
| `alloy_type` | 见 `references/data-dictionary.md` | 铝合金类型 |
| `temperature` | `room`(默认) / `high` / 具体数字（如 `300`） | `room` 用 `v_性能_室温`（排除 low 置信度与高温）；`high` 或数字用 `v_性能_高温` |
| `exclude_low` | `true`(默认) | 是否排除 `置信度=low` 记录 |
| `agg` | `max`/`min`/`avg`/`count`/`list`/`distribution`/`group_summary` | 见下表 |
| `group_by` | `state`/`temperature`/`unit`/`brand`/`material`/`alloy_type` | `agg=group_summary` 时必填 |
| `limit` | 1–100 | 默认 10；`max/min` 建议 1 |
| `value_gt`/`value_gte`/`value_lt`/`value_lte` | 数字 | 数值阈值（工艺参数、性能筛选） |
| `unit` | `MPa`、`%`、`HV`…… | 硬度必须分单位比较（不写 `unit` 时自动改为 `group_summary` + `group_by="unit"`） |
| `level` | `document`(默认) / `sample` | `cooccurrence` 的统计粒度 |

### 3. 聚合选择

| `agg` | 输出 | 适用 |
|---|---|---|
| `max` / `min` | 逐条明细（含 `文献编号`、`出处`） | “最高/最低多少，来自哪篇” |
| `avg` | 样本数、平均值、最小值、最大值、文献数 | “平均多少” |
| `count` | 记录数/文献数/材料数/样品数 | “有几条 / 涉及几篇” |
| `list` | 明细列表 | “列几条” |
| `distribution` | 取值 → 条数（降序） | “最常见的三个取值” |
| `group_summary` | 分组 → 样本数/均值/极值 | 按状态、温度、单位对比 |

### 4. 意图 → 规格（一次成功的写法）

| 问题 | 规格 |
|---|---|
| 6082 抗拉强度最高多少，来自哪篇 | `{"kind":"property","property":"抗拉强度","agg":"max","brand":"6082","limit":1}` |
| 6082 抗拉强度平均多少，几条数据 | `{"kind":"property","property":"抗拉强度","agg":"avg","brand":"6082"}` |
| 6061 抗拉强度有几条 | `{"kind":"property","property":"抗拉强度","agg":"count","brand":"6061"}` |
| T6 与挤压态的屈服强度均值 | `{"kind":"property","property":"屈服强度","agg":"group_summary","group_by":"state","states":["T6","挤压态"]}` |
| 6082 在 300/400 ℃ 的强度 | `{"kind":"property","property":"抗拉强度","agg":"group_summary","group_by":"temperature","brand":"6082","temperature":"high"}` |
| 时效温度最常见的三个取值 | `{"kind":"process","parameter":"最终人工时效保温温度","agg":"distribution","limit":3}` |
| 7075 全族抗拉强度最高 | `{"kind":"property","property":"抗拉强度","agg":"max","brand":"7075","brand_match":"family","limit":1}` |
| 同时有抗拉强度和伸长率的文献数 | `{"kind":"cooccurrence","properties":["抗拉强度","伸长率"],"level":"document"}` |
| 成分里 Si 含量最高的材料 | `{"kind":"composition","element":"Si","agg":"max","limit":1}` |
| 6082 的成分有哪些元素 | `{"kind":"composition","brand":"6082","agg":"list","limit":20}` |
| 固溶温度高于 500 度的样品数 | `{"kind":"process","parameter":"固溶保温温度","agg":"count","value_gt":500}` |
| 硬度（不能跨单位） | `{"kind":"property","property":"硬度","agg":"group_summary","group_by":"unit"}` |

不写 `unit` 的硬度查询（`max/min/avg`）会被自动改写成按单位分组，`data.query_spec` 里能看到实际执行的规格。

拿不准就先调用一次 `question`（中文原句），返回的 `data.query_spec` 就是等价规格，可在下一轮修正后走 `query`。

`question` 的规则路由覆盖：4 位牌号（6082）、带后缀牌号（`6082-T6` → 牌号 + 状态）、单字母短牌号（`A357`/`A356`）、“最高/最大/最厚/最长…”“最低/最小/最薄…”“平均/均值”“几~/多少~”“最常见/分布”等问法，以及“全族/同族/整个系列”这种族口径。只给牌号不给性能（如“6061 有几条数据”）会返回 `UnrecognizedQuestion` 并提示补性能名，而不会静默做全库统计。

## 步骤

1. 判定 `kind`，抽取牌号/元素/工艺参数/性能名；性能名必须是 `抗拉强度`、`屈服强度`、`伸长率`、`抗压强度`、`硬度` 之一（“强度”默认 `抗拉强度`，并在答案中说明）。
2. 判定口径：
   - 没提温度 → `temperature="room"`，不要用 `v_性能` 全量表。
   - 明确高温（300 ℃、热拉伸）→ `temperature="high"` 或具体温度数字，答案必须带测试温度。
   - 牌号只给基号且用户要“整个系列” → `brand_match="family"`；否则保持默认 `prefix`，并在答案里说明口径（`question` 模式下出现“全族/同族/整个系列/全系列/该系列/所有牌号”会自动切到 `family`）。
3. 判定动作：要“哪一篇/哪一条”用 `max/min`；要“平均”用 `avg`；要“几条/几篇”用 `count`；要“对比”用 `group_summary`；要“最常见取值”用 `distribution`。
4. 只填必需字段，调用一次。返回 `data.rows`/`data.statistics` 即为答案主体，`evidence` 为逐条出处，`warnings` 必须写进回答。
5. 若 `status="error"`：按 `error.code` 修正 —— `UnsupportedValue` 看 `error.hint` 里的可选值；`TextParameter` 说明该工艺参数是文本型，改用 `distribution`/`list`；`InvalidSpec` 检查字段拼写与必填项。

## 输出与来源

- `data.rows`：答案数据；`data.statistics`：样本数/均值/极值/文献数（`count` 模式给记录数、文献数、材料数、样品数）。
- `data.sample_size`：符合口径的**总条数**（不是返回行数）；`data.row_count`：本次返回行数。
- `evidence`：最多 20 条逐条证据，字段 `document_id`（文献编号）、`location`（表格/页码/汇总表行号）、`value`、`unit`、`sample_id`；聚合结果会按分组各取若干条。
- `warnings`：必须转述的口径风险 —— 样本量过少（<10 偏少、<3 过少）、`v_性能` 全表混入高温/低置信度、硬度多单位、中文文献仅汇总表行号、`meta_边界` 与实时统计不一致。
- `data.notes`：本次意图识别说明（识别到的牌号/性能/聚合方式），用于核对规格。
- `data.boundary`：目标牌号的抗拉/屈服/伸长室温条数与充足性提示。

## 缺失条件与失败处理

| 情况 | 返回 | 回答方式 |
|---|---|---|
| 数据库无匹配记录 | `status=ok`、`rows=[]`、`warnings` 含“数据库中没有该数据” | 直接说数据库没有该数据，不推测 |
| 牌号库中没有 | `status=error`、`UnknownBrand` + `hint` 里的相近牌号 | 说明库里没有该牌号，或改用 `hint` 中的相近牌号 |
| 工艺参数是文本型却做数值聚合 | `status=error`、`TextParameter` | 改用 `distribution`/`list`，按原文取值回答 |
| 手写 SQL 含写操作/多语句/未知表 | `status=error`、`NotReadOnly`/`MultipleStatements`/`ForbiddenObject` | 改回 `query` 规格 |
| 手写 SQL 列名错 | `status=error`、`SqlRejected` + `hint` 列出视图列 | 按 `hint` 修正或改回 `query` |
| 返回带 `warnings` | `status=ok` | 必须把告警写进答案（样本量、口径、多单位、溯源弱） |
