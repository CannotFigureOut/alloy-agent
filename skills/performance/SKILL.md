# 铝合金性能预测

## 什么时候调用

对一组已知成分和工艺调用一次 `performance`，返回抗拉强度、屈服强度与伸长率。实现对应 V22.1 工作台采用的 AlloyPilot V21 正向模型。只给部件、性能目标或元素上下限时，先请用户提供一组确定的配方。此 Skill 不做逆向搜索，重复同一输入也不能用于评估实验重复性。

## 对话示例

在主对话框输入以下任一行，选择包含“铝合金性能预测”的方案并确认。规划和对话解读沿用宿主的模型设置。第一行对应工作台 D1447，预期抗拉约 345.75 MPa、屈服约 309.56 MPa、伸长率约 16.14%。

```text
预测 6xxx 挤压 人工时效 Mg=0.824 Si=0.862 Cu=0.330 Mn=0.548 Fe=0.21 Cr=0.06 固溶温度=530℃ 固溶时长=120min 时效温度=140℃ 时效时长=10h
仅成分 Mg=0.8 Si=0.9
预测 {"mg":0.488,"si":0.91,"cu":0.063,"mn":0.0445,"zn":0.004,"fe":0.18,"cr":0.018,"ti":0.018,"family":"6xxx","route":"sheet","process":"heat_treatment","state":"artificial_aged","age":180,"hours":0.3333333333}
```

对话解析支持以上带标签的格式、单个 JSON 对象或 `{"input": {...}, "mode": "full"}`。中文标签之间以空格或逗号分隔。可用“6xxx”“挤压”“人工时效”“自然时效”“Al-Si”“高压压铸”“反压铸造”“铸态”。其他路线建议用 JSON。数值范围、多组配方、多段工艺的自由文本不能自动转成一组输入。请核对返回的 `data.input`。

## 在项目中直接调用

在仓库根目录使用项目虚拟环境。下例通过注册表执行实际离线模型，不经过规划器、不需要密钥。推理只用 Python 3.12 及以上版本的标准库，注册表使用项目原有依赖。

```python
import asyncio
from app.registry import Registry

result = asyncio.run(Registry().execute("performance", {
    "input": {
        "Mg": 0.824, "Si": 0.862, "Cu": 0.330, "Mn": 0.548, "Fe": 0.21, "Cr": 0.06,
        "family": "6xxx", "route": "extrusion", "process": "extrusion",
        "state": "artificial_aged", "ss": 530, "ssmin": 120, "age": 140, "hours": 10
    },
    "goals": {"tensile": 320, "yield_strength": 180, "elongation": 12}
}))
print(result)
```

在异步函数中直接使用 `await registry.execute("performance", payload)`。标准编排器仍可传入 `scenario`、`goals`、`message`、`round`、`previous`。优先使用显式 `input`，其次解析本轮消息中的指定配方。也可由同轮的 composition、process 或 alloy_design 步骤在成功结果的 `data.performance_input` 中传入 `{"input": {...}, "mode": "full"}`，须明确选择一组候选，不跨轮拼接数据。仅调用模型可使用 `from skills.performance.predict import predict` 并传入 `predict(row, "full")`。

## 输入约定

- 成分为单个元素的质量百分数，Al 为余量，元素符号不区分大小写。至少两种已知正含量元素，已列总和小于 100。未知数值可留空或用 null，避免把未报告值改成零。
- 默认 `full` 同时需要 family、route、process、state。可选 direction。固溶温度 ss 用 ℃、保温时间 ssmin 用 min。人工时效 age 用 ℃、hours 用 h，按对给出。多段时效可用 age2/hours2、age3/hours3。stretch 为预拉伸百分数。各目标对工艺字段的响应不同，伸长率模型未单独学习固溶保温时长或自然时效天数效应。
- 明确指定 `mode="chem"` 时仅传合金元素，使用独立的仅成分粗筛模型。不要在缺少工艺时自行切换模式。
- goals 为可选的严格下限。tensile 和 yield_strength 用 MPa，elongation 用 %。目标只影响余量比较。未提供给本 Skill 的指标没有比较项。

## 返回与解读

- `needs_input` 时展示 warnings 并请求补充，禁止自行填充配方或猜测工艺。
- `ok` 时按 `data.pred` 和 `data.units` 引用 UTS、YS、EL，明确标记为模型预测。报告 `data.comparison` 中的阈值、余量和是否严格超过目标。evidence 区分 target 和 prediction。结果中 `experiment_verified` 为 false。
- 同时转述 warnings 和 `data.support` 中的适用范围、伸长率参考分组及平均绝对误差（百分点）。伸长率混合了多种文献口径，路线误差不能充当单点置信区间。高压压铸路线对高伸长率样品存在漏判，禁止据此直接淘汰方案。三项预测均越线也不能认定部件合格。

## 开发复核

权重位于本目录下的 weights。full、chem 保存数值特征和模型系数，strength 保存混合强度模型，support 保存适用域和分组误差。均为 gzip 压缩的 JSON，运行时无需下载，无需原工作台或桌面路径。若已有原 V21 工程，在装有 NumPy 的开发环境中可运行 `python skills/performance/export_weights.py <V21目录>` 重新导出。该命令会覆盖此目录下的权重。

```bash
uv run --no-sync python -m pytest -q tests/test_performance.py tests/test_performance_api.py
```
