# 查询规格（query spec）参考

`query` 是对象。本 Skill 只接受下表中的字段，出现任何其他字段会返回 `status=error`、`error.code=UnknownSpecField`（避免拼写错误被静默忽略、算出错误结果）。

## 字段总表

| 字段 | 类型 | 默认 | 说明 |
|---|---|---|---|
| `kind` | `property` / `composition` / `process` / `cooccurrence` | 必填 | 查询意图 |
| `property` | `抗拉强度` / `屈服强度` / `伸长率` / `抗压强度` / `硬度` | — | `kind=property` 必填 |
| `element` | 成分元素符号，如 `Si`、`Mg`、`Ti+Zr` | `null` | `kind=composition` 可选；不写时只允许 `agg=list/count`，用于列出某材料的成分明细 |
| `parameter` | 工艺参数名，如 `固溶保温温度` | — | `kind=process` 必填 |
| `properties` | 2–3 个性能名数组 | — | `kind=cooccurrence` 必填 |
| `brand` | 字符串 | — | 与 `brands` 互斥 |
| `brands` | 字符串数组 | `[]` | 多个牌号时配合 `group_by=brand` |
| `brand_match` | `prefix` / `family` / `exact` | `prefix` | 见下方“牌号匹配” |
| `state` / `states` | 状态字符串 / 数组 | `[]` | `T6`、`T4`、`挤压态`、`铸态`、`O` 等 |
| `alloy_type` | 字符串 | `null` | 铝合金类型（见数据字典） |
| `temperature` | `room` / `high` / 数值（℃） | `room` | 见下方“温度口径” |
| `exclude_low` | 布尔 | `true` | 是否排除 `置信度=low` |
| `agg` | `max` / `min` / `avg` / `count` / `list` / `distribution` / `group_summary` | `list` | 聚合方式 |
| `group_by` | `state` / `temperature` / `unit` / `brand` / `material` / `alloy_type` | `none` | `group_summary` 必填 |
| `level` | `document` / `sample` | `document` | 仅 `cooccurrence`：按文献还是按样品统计 |
| `limit` | 1–100 | 10 | 返回行数上限（`max`/`min` 通常 1） |
| `order` | `desc` / `asc` | `desc` | `agg=list` 的数值排序方向 |
| `unit` | 字符串 | `null` | 单位过滤；硬度不指定 `unit` 且 `agg` 为 `max`/`min`/`avg` 时自动转为 `group_summary` + `group_by="unit"` |
| `value_gt` / `value_gte` / `value_lt` / `value_lte` | 数值 | — | 数值阈值（工艺参数、性能筛选） |

## 牌号匹配

| `brand_match` | 生成的 SQL | 适用 |
|---|---|---|
| `prefix`（默认） | `材料 LIKE '6082%'` | 用户只给基号，且满足于 `6082`、`6082-T6`、`6082-O` |
| `family` | `材料 IN (SELECT 材料 FROM samples WHERE 牌号 LIKE '%6082%')` | 需要覆盖 `AA6082`、`EN AW-6082`、`Sc-Zr-6082` 等标准/改性写法 |
| `exact` | `材料 = '6082'` | 严格等于某个材料名 |

牌号不存在时返回 `error.code=UnknownBrand`，`hint` 给出相近牌号，不会返回空结果让模型误以为“数据库没有该数据”。

`question` 模式下，问题里出现“全族 / 同族 / 整个系列 / 全系列 / 该系列 / 系列内 / 所有牌号”时自动使用 `brand_match=family`，并在 `data.notes` 里说明。

## 温度口径

| `temperature` | 视图 | 含义 |
|---|---|---|
| `room`（默认） | `v_性能_室温` | `测试温度 IS NULL` 且排除 low 置信度 |
| `high` | `v_性能_高温` | 有 `测试温度` 的记录，回答必须写温度 |
| `300`（数值） | `v_性能_高温` + `测试温度 = 300` | 单个温度点 |

`exclude_low=false` 时改用 `v_性能` 并按 `测试温度 IS NULL / IS NOT NULL` 细分；一般不需要。

## 生成 SQL 的形状

| `agg` | SQL 形态 | 输出列 |
|---|---|---|
| `max`/`min` | `SELECT … ORDER BY 数值 DESC/ASC LIMIT ?` | 材料, 状态, 样品ID, 文献编号, 数值, 单位, 出处, 置信度 |
| `list` | 同上（`order` 可反转） | 同上 |
| `avg` | `COUNT(*), ROUND(AVG(数值),1), MIN, MAX, COUNT(DISTINCT 文献编号), COUNT(DISTINCT 材料)` | 样本数, 平均值, 最小值, 最大值, 文献数, 材料数 |
| `count` | `COUNT(*), COUNT(DISTINCT 文献编号), COUNT(DISTINCT 材料), COUNT(DISTINCT 文献编号\|\|样品ID)`（`composition` 额外加 `COUNT(DISTINCT 元素)`） | 记录数, 文献数, 材料数, 样品数（成分另有 元素数） |
| `distribution` | `GROUP BY 取值 ORDER BY 条数 DESC, 取值 DESC`（文本型工艺参数按 `数值文本` 分组） | 取值, 条数 |
| `group_summary` | `GROUP BY <group_by 列> ORDER BY 样本数 DESC` | 分组, 样本数, 平均值, 最小值, 最大值 |

`cooccurrence`：`SELECT … GROUP BY 文献编号（或 文献编号||样品ID） HAVING COUNT(DISTINCT 属性名)=n`，返回满足条件的文献/样品数与文献编号证据。

## 手写 SQL（`sql` 模式）

只在规格无法表达时使用。执行前会校验：

- 只允许**一条** `SELECT`/`WITH`；出现写关键字（INSERT/UPDATE/DELETE/DROP/PRAGMA/ATTACH…）或 `;` 多语句 → `NotReadOnly` / `MultipleStatements`；
- 只允许访问白名单视图/表（见数据字典），禁止 `sqlite_master`；
- 只允许白名单函数（`AVG/COUNT/MIN/MAX/ROUND/SUM/COALESCE/LIKE/…`）；
- 5 秒语句超时 + `PRAGMA query_only=ON` + 只读连接；
- 列名错误会返回 `SqlRejected`，`hint` 直接列出该视图的列。

`sql` 模式无法自动补出处：如果结果里没有 `文献编号`/`出处`，会返回告警“不满足可追溯要求”。需要出处请用 `query` 规格。

## 错误码

| `error.code` | 触发 | 修复 |
|---|---|---|
| `InvalidSpec` | 缺必填字段、类型错误、`group_summary` 缺 `group_by` | 按 `hint` 补字段 |
| `UnknownSpecField` | 出现不支持的字段（含拼写错误） | 删除或改正字段名 |
| `UnsupportedValue` | `kind`/`property`/`agg`/`temperature` 等取值非法 | 按 `hint` 的可选值 |
| `UnknownBrand` | 牌号在库中不存在 | 用 `hint` 的相近牌号，或去掉牌号 |
| `UnknownElement` / `UnknownParameter` / `UnknownProperty` | 元素/参数/性能名不存在 | 用 `hint` 的候选列表 |
| `TextParameter` | 文本型工艺参数做数值聚合 | 改 `agg=distribution` 或 `list` |
| `NotReadOnly` / `MultipleStatements` / `ForbiddenObject` / `SqlRejected` | 手写 SQL 不合规 | 改回 `query` 规格 |
| `DatabaseNotFound` | 未找到 `alloy.db` | 放到仓库根目录 `data/alloy.db` 或设置 `ALLOY_QUERY_DB` |
| `UnrecognizedQuestion` | 中文问题无法路由 | 改用 `query` 规格 |
