# WorkBuddy 本地样例 · Saved data exercises

从下表选一份虚构 JSON 保存到工作区，关闭联网和外部工具。将对应指令交给 WorkBuddy。每条都能手算核对。不要提供密钥、账号、真实评论或任务凭据。

| 文件 | 仅使用本地文件的指令 | 验收结果 |
|---|---|---|
| [视频号逐字稿](channels-transcript.json) | 只读 channels-transcript.json。把每段的秒数转换成时分秒和毫秒，保留原文。 | 00:00:59.800 至 00:01:01.250，时长 1450 毫秒 |
| [抖音星图报价](xingtu-budget.json) | 只读 xingtu-budget.json。筛选与 deliverable 相同的报价，比较预算，解释为什么不取最低价。 | 视频 5400 元，超 400 元。图文 3200 元不符合需求 |
| [小红书蒲公英成本](pgy-cost-history.json) | 只读 pgy-cost-history.json。按日期正序计算 CPM 变化，说明分母。 | 80 涨至 100，以 80 为基数，上涨 25% |

如果返回下降 20%，先看日期排序。如果看到 1.45 毫秒，检查输入单位。如果助手推荐图文，检查筛选条件。可把同一个 JSON 粘贴到对应的 [Dify 工作流](https://github.com/onefeedapi/dify-plugin-onefeedapi/releases/tag/research-workflows-v1) 独立复核。

Use one synthetic JSON file at a time with external tools disabled. Check the clip duration, filter quotes by deliverable, or sort observations by date before calculating change. The same inputs work in Dify.

[按任务选择技能](https://github.com/onefeedapi/skills/blob/main/FIELD-GUIDE.md) · [查看 MCP 参数与费用](https://github.com/onefeedapi/onefeedapi-mcp/blob/main/guides/preview.md)
