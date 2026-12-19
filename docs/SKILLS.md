# Skill 格式与开发接口

这是项目自己的 Skill 插件协议，不等同于 ADK 的内建 SkillService。SKILL.md 负责自然语言操作说明，manifest.json 是执行与校验契约。

## 最小目录

```text
skills/performance/
  manifest.json
  SKILL.md
  references/          可选，后续手动按需加载；当前无自动资源读取器
```

## manifest.json 字段

| 字段 | 含义 |
|---|---|
| id / name / description | 唯一 ID、名称、L1 能力摘要 |
| version / stage | 插件版本，工作流阶段 |
| status | planned 返回未实现；ready 才加载实际处理器 |
| transport | python 或 mcp |
| entrypoint | python 模式 `包.模块:异步函数` |
| instructions | 本插件目录内的 SKILL.md 相对路径 |
| input_schema / output_schema | JSON Schema 2020-12 |
| timeout_seconds | 可选，单次执行等待上限（秒）；缺省用 `SKILL_TIMEOUT_SECONDS` |
| mcp | mcp 模式的服务与工具配置 |

六个完整示例在 skills/*/manifest.json。新增 ID 可被目录发现；要让新 ID 加入调度，还需修改 app/workflow.py 的 STAGES。当前固定六阶段，不会自动将任意新插件插入流程。插件更新后重启应用。

## SKILL.md 建议格式

```markdown
# 能力名称
## 触发
## 目标
## 输入
## 步骤
## 输出与来源
## 缺失条件与失败处理
```

正文只在阶段触发时读取，不应存 API 密钥。读取路径必须位于当前 Skill 目录中。

## Python 插件

1. 新建 `app/my_performance.py`，实现 `async def handle(payload: dict) -> dict`。
2. manifest 改为 `status: ready`、`transport: python`、`entrypoint: app.my_performance:handle`。
3. 按现有 input_schema 接收参数；按 output_schema 返回结构化结果。

```python
async def handle(payload: dict) -> dict:
    # 用可信模型或数据库替换此处。没有模型就保留未实现。
    return {
        'status': 'not_implemented',
        'skill_id': 'performance',
        'data': {},
        'evidence': [],
        'warnings': ['尚未接入预测模型']
    }
```

状态为 ok 也必须提供真实来源；基础框架只校验结构，不能自动验证来源真伪。领域开发者还应校验元素总质量分数、输入适用域、候选数量、来源和单位。运行耗时较长的同步计算应使用 asyncio.to_thread 或独立任务服务，避免阻塞事件循环。

### 执行超时契约

- Python handler 必须是 `async def`，控制器以独立任务执行并施加超时等待；阻塞 I/O、子进程或同步计算必须通过 `asyncio.to_thread` 或子进程包装，使取消能及时生效。
- 等待上限优先级：恢复请求的 `timeout_seconds` > manifest 的 `timeout_seconds` > 环境变量 `SKILL_TIMEOUT_SECONDS`（默认 90 秒）。
- 超时不会把整次运行判为 failed，也不会丢弃超时任务：控制器保存已完成阶段输出与恢复点，运行进入 `suspended` 并释放会话锁，超时的 Skill 任务继续在后台运行（`result.suspended.background.status=running`），前端可继续提问，也可手动恢复执行、跳过当前步骤或停止任务。
- 后台任务返回结果后，控制器把结果写回检查点（`background.status=ready`）；若会话空闲且并发名额允许，自动从该阶段继续执行剩余步骤，否则排队等待当前任务结束后自动继续。后台任务抛错时运行标记为 failed 并给出错误信息。
- 恢复重试同一阶段时不会重跑此前已完成的阶段；用户选择跳过时该阶段不调用处理器，直接写入 `status=skipped` 的结果并继续后续步骤（`ok`/`not_implemented` 之外的第三种状态，调度器不会把它当真实输出用于结论）。手动重试/跳过会先取消后台任务，不消费其迟到结果。
- 服务重启后无法保留的后台任务会被标记为 `interrupted`，运行保持 `suspended`，可手动恢复执行、跳过或停止。
- 用户停止任务、手动重试/跳过或删除会话时，控制器取消后台任务；底层调用若无法硬中断，等待 `SKILL_SUSPEND_GRACE_SECONDS`（默认 2 秒）宽限期后分离任务并丢弃结果，避免阻塞对话与其他会话。

## 检索型插件：用查询规格代替手写 SQL

`alloy-literature-search` 和 `alloy-database-query` 是两个已实现的 ready 插件，共同点是**把“生成查询”从模型手里收回插件**：模型只输出结构化规格（`query`）或中文原句（`question`），插件负责编译 SQL、执行和补出处，因此一次调用即可拿到正确数值。

`alloy-database-query` 的实现要点可复用到其他结构化数据源：

1. **白名单字段**：`query` 只接受 `data-dictionary.md` 中列出的字段，未知字段直接 `UnknownSpecField`，避免拼写错误被静默忽略后算出错误结果。
2. **正确口径内置在编译层**：默认查室温视图 `v_性能_室温`（而不是混入高温记录的 `v_性能`），硬度不指定单位时自动按单位分组，牌号默认前缀匹配并提示 `brand_match=family` 的差异。
3. **只读执行**：`sqlite3` 以 `mode=ro` 打开，`PRAGMA query_only=ON`，authorizer 白名单限制表/视图/函数，配合语句超时；`sql` 模式是逃逸口，规格表达不了时才用。
4. **结果自带证据与告警**：`evidence` 给出文献编号/出处，`warnings` 说明样本量、口径、单位与溯源强度；空结果显式告警“数据库中没有该数据”，不允许模型补空。
5. **数据随仓库走**：默认读取仓库根目录 `data/alloy.db`（随仓库提交，约 956 KB），可用环境变量 `ALLOY_QUERY_DB` 或 `connection.local.json` 的 `db_path` 指向外部数据库；应用自身运行库在 `data/app.db`，不进版本库。

`status=error` 时返回错误码（`UnknownBrand`、`TextParameter`、`SqlRejected`…）和 `hint`，模型据此在一次重试内修正，而不是猜一个数字。


## MCP stdio 接入

把 performance manifest 改为 ready/mcp，增加：

```json
{
  "mcp": {
    "type": "stdio",
    "command": "/absolute/path/to/python",
    "args": ["-m", "app.mcp_server"],
    "tool": "interface_check"
  }
}
```

Windows command 使用实际 Python 绝对路径，JSON 中反斜杠需转义。命令必须在项目根目录下运行，或让插件模块已安装。上述 MCP 演示只返回“连接正常、模型未接入”，不会预测材料性能。

`mcp.type=streamable_http` 时使用 `url` 和 `tool`；HTTP 通道代码已预留，本次未测试远程端点。API token 可从服务端配置扩展 headers 处理，当前 HTTP 示例不实现鉴权。

MCP 服务的工具参数必须接受 scenario、goals、message、round、previous 五个字段，或者由开发者扩展适配器。结果必须是统一 output_schema 的 JSON。优先读取 MCP structuredContent，回退读取 text block 的 JSON。不要向 stdio stdout 打印普通日志。

## 证据类型

`evidence` 的 kind 区分 target / prediction / literature / measurement，source 是模型版本、文献标识或实验记录。单位字段建议明确 MPa、%、wt.%、°C 等，组织/工艺状态需要一起记录。空 evidence 表示没有证据，不表示通过验证。
