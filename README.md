# WorkBuddy 小红书评论分析与社媒工作流 · Analyze RedNote comments with WorkBuddy, Dify and n8n

[WorkBuddy 本地练习与验收数据 / Three saved JSON examples](workbuddy/examples/README.md)

OneFeedAPI 提供小红书笔记搜索、抖音热榜和微信公众号文章查询等 296 项接口，覆盖 22 个平台。可先查看[实时价格](https://onefeedapi.com/zh/pricing/?utm_source=github&utm_medium=referral&utm_campaign=agent-integrations)，再决定是否调用。请求失败不扣费。成功返回空列表可能计费，批量任务按成功子请求结算。

Search RedNote notes, check Douyin trends or retrieve WeChat articles across 22 platforms and 296 operations. Check [live prices](https://onefeedapi.com/pricing/?utm_source=github&utm_medium=referral&utm_campaign=agent-integrations) before making a request. Failed requests are free. Successful empty pages can cost credits. Batch jobs charge only for successful components.

[中文教程](README.zh-CN.md) · [English guide](README.en.md)

[免费注册并领取试用额度](https://onefeedapi.com/console/?utm_source=github&utm_medium=referral&utm_campaign=agent-integrations&utm_content=readme_zh&capability=xiaohongshu.notes.comments.list) · [查看定价](https://onefeedapi.com/zh/pricing/?utm_source=github&utm_medium=referral&utm_campaign=agent-integrations&utm_content=readme_zh) · [Sign up for trial credit](https://onefeedapi.com/en/console/?utm_source=github&utm_medium=referral&utm_campaign=agent-integrations&utm_content=readme_en&capability=xiaohongshu.notes.comments.list) · [Pricing](https://onefeedapi.com/pricing/?utm_source=github&utm_medium=referral&utm_campaign=agent-integrations&utm_content=readme_en)

要判断买家在问什么，先选一篇笔记，按评论编号合并已有分页，再统计问题。在随附的背包案例中，两页共 8 行，去掉重复编号 101 和 102 后只剩 6 条，发货咨询从 4 行降为 2 条。

For a product FAQ, start with one note and combine the saved pages before labeling questions. In the backpack example, removing IDs 101 and 102 on their second appearance cuts eight rows to six and four shipping questions to two.

| 中文接口文档 | API reference |
|---|---|
| [小红书笔记评论](https://onefeedapi.com/zh/apis/xiaohongshu/notes/comments/list/?utm_source=github&utm_medium=referral&utm_campaign=agent-integrations&utm_content=reference_zh) | [Xiaohongshu note comments](https://onefeedapi.com/apis/xiaohongshu/notes/comments/list/?utm_source=github&utm_medium=referral&utm_campaign=agent-integrations&utm_content=reference_en) |
| [小红书笔记搜索](https://onefeedapi.com/zh/apis/xiaohongshu/notes/search/?utm_source=github&utm_medium=referral&utm_campaign=agent-integrations&utm_content=reference_zh) | [Xiaohongshu note search](https://onefeedapi.com/apis/xiaohongshu/notes/search/?utm_source=github&utm_medium=referral&utm_campaign=agent-integrations&utm_content=reference_en) |
| [抖音热榜](https://onefeedapi.com/zh/apis/douyin/trends/list/?utm_source=github&utm_medium=referral&utm_campaign=agent-integrations&utm_content=reference_zh) | [Douyin hot search board](https://onefeedapi.com/apis/douyin/trends/list/?utm_source=github&utm_medium=referral&utm_campaign=agent-integrations&utm_content=reference_en) |
| [微信公众号文章列表](https://onefeedapi.com/zh/apis/wechat_mp/accounts/articles/list/?utm_source=github&utm_medium=referral&utm_campaign=agent-integrations&utm_content=reference_zh) | [WeChat Official Account articles](https://onefeedapi.com/apis/wechat_mp/accounts/articles/list/?utm_source=github&utm_medium=referral&utm_campaign=agent-integrations&utm_content=reference_en) |

[小红书评论批量导出到 Excel](https://onefeedapi.github.io/agent-integrations/comment-audit/) · [Export RedNote comments to CSV](https://onefeedapi.github.io/agent-integrations/comment-audit/#en)

用 Python 从笔记链接分页读取一级评论，或将已保存的 JSON 导入 n8n。下载示例 CSV，核对重复编号对统计结果的影响。

[社媒接口查找器 · API Finder](https://onefeedapi.github.io/agent-integrations/) · [Postman GET 请求示例集](postman/) · [Open WebUI 工具](openwebui/) · [Streamlit 分析看板](streamlit/)

查找器和示例分析无需密钥。Postman 实时请求可能计费。静态目录也可用 [Hugging Face Spaces](docs/) 部署。

[5 个离线分析场景 · Dify 和 n8n 模板](workflows/)

[中文文档](https://onefeedapi.com/zh/docs/?utm_source=github&utm_medium=referral&utm_campaign=agent-integrations) · [MCP](https://onefeedapi.com/mcp/?utm_source=github&utm_medium=referral&utm_campaign=agent-integrations) · [定价](https://onefeedapi.com/zh/pricing/?utm_source=github&utm_medium=referral&utm_campaign=agent-integrations) · [控制台](https://onefeedapi.com/console/?utm_source=github&utm_medium=referral&utm_campaign=agent-integrations)

先试一句「只查小红书笔记搜索所需参数和费用，不执行付费请求」。下列为 OneFeedAPI 维护的社区接入包，市场审核和客户端兼容性需分别确认。

| 环境 | 文件 | 使用方式 |
|---|---|---|
| DeepSeek Harness | [独立连接器](https://github.com/onefeedapi/dsh-onefeedapi) | 使用 DSH 插件加载 OneFeedAPI MCP，适用于 Harness 环境 |
| WorkBuddy | [连接器 ZIP](packages/workbuddy-onefeedapi.zip) | 面向开发者开放平台，要求 4.23.0+，用 token 表单输入用户自己的专用密钥。发布前核对[官方要求](https://open.workbuddy.cn/docs/connector) |
| OpenClaw | [技能包](packages/openclaw-skills.zip) · [免费预览](openclaw/preview.json) · [授权查询](openclaw/config.json) | 解压后将所需子目录复制到工作区 skills/，避免覆盖同名技能。按[配置说明](https://docs.openclaw.ai/gateway/config-extensions)将选定的 mcp.servers.onefeedapi 合并至现有配置，重启并检查工具列表。授权查询需要在进程环境中配置 ONEFEED_API_KEY |
| 扣子 | [OpenAPI 文件](coze/openapi.json) | 在私有工作空间按[已有服务插件](https://docs.coze.cn/guides_services)配置六个 GET 工具。仅在支持的版本导入，否则按文件手动配置。鉴权选用户独立 Bearer，X-Max-Price 与 Idempotency-Key 为必填请求头。若运行环境无法传递这两个头，停止发布 |
| Dify | [源码与设置](dify/) | 用官方 CLI 执行 dify plugin package ./dify。先用 describe_api 查价，审核通过后才进入 fetch_page，设置每次的预算和请求号 |

## 技能目录

- [竞品监测 · Competitor monitor](skills/competitor-monitor/SKILL.md)
- [公众号简报 · WeChat brief](skills/wechat-brief/SKILL.md)
- [达人筛选 · Creator shortlist](skills/creator-shortlist/SKILL.md)
- [评论分析 · Comment themes](skills/comment-themes/SKILL.md)
- [小红书选题 · Xiaohongshu topic ideas](skills/note-ideas/SKILL.md)
- [抖音热点 · Douyin trend brief](skills/douyin-trends/SKILL.md)
- [品牌舆情 · Brand listening](skills/brand-listening/SKILL.md)
- [抖音账号分析 · Douyin profile review](skills/profile-brief/SKILL.md)
- [海外社媒趋势 · Cross-platform topics](skills/global-trends/SKILL.md)
- [视频文案提取 · Video transcript](skills/video-text/SKILL.md)

## 费用和隐私

仅用公开关键词、账号或作品编号。不要提交客户名单、私信或密钥。查询参数会发送给 OneFeedAPI 并可能记录在用量日志中。真实请求按次计费，失败请求不扣费，成功返回空列表可能计费。每个新页面使用独立的幂等标识，24 小时内完全相同的重放才可复用。关闭自动重试，超时先核对账本。每次限价不能代替总预算，在工作流外层设置总额和人工确认节点。技能指令不能强制阻止模型操作。切勿把共用密钥放进公开机器人。

## 如何让智能体查小红书笔记评论？如何控制费用？

先用笔记编号或链接确定目标，再选时间或热度排序。若只想知道能查什么、一次多少钱，下列命令无需密钥，也不会抓取评论。

```sh
npx -y onefeedapi@0.1.1 describe xiaohongshu.notes.comments.list
```

2026-12-15 用公开 CLI 读取的接口说明如下。价格可能调整，每次运行前应重新查看。

| 问题 | 接口说明 |
|---|---|
| 请求路径 | `GET /v1/xiaohongshu/notes/comments/list` |
| 如何指定笔记？ | 用 `id` 传 24 位十六进制编号，或用 `url` 传笔记链接、分享文案或短链。 |
| 能按点赞量看评论吗？ | `sort=popular` 按热度排列，默认 `latest` 按时间倒序。 |
| 能自动翻到下一页吗？ | 本次参数表只列出 id、url、sort。不要自行添加 page 或 cursor，也不要将一批结果称为全量评论。 |
| 费用是多少？ | 本次元数据中 price 和 max_charge 均为 0.02 美元。没有执行付费请求，无法据此判断结果条数或实际扣款。 |

给智能体的试用指令

> 只用 find 和 describe 查小红书笔记评论接口。列出参数、排序、分页限制和美元单次上限。不要执行 call、不要索取密钥，等我确认。

### 在不同客户端如何配置？

- **OpenClaw** 可先合并 [只读配置](openclaw/preview.json)，检查工具列表只包含 find 和 describe。若出现 call，先停用连接检查配置。
- **Dify** 在私有工作流运行 describe_api，将 capability 填为 `xiaohongshu.notes.comments.list`。在人工确认前不要连接 fetch_page。凭据仅放在工具提供方的安全配置中。
- **扣子** 的 [OpenAPI 文件](coze/openapi.json) 包含实际数据工具。先在外部运行上面的查价命令。只有支持按用户鉴权、限价和幂等请求头的工作空间才适合开启查询。
- **WorkBuddy** 的 [连接器包](packages/workbuddy-onefeedapi.zip) 用于开发者导入。提交前应在测试环境检查密钥字段、工具权限和错误提示。
- **DeepSeek Harness** 可从 [npm](https://www.npmjs.com/package/@onefeedapi/dsh/v/0.1.0) 安装 [OneFeedAPI 连接器](https://github.com/onefeedapi/dsh-onefeedapi)。先在无密钥环境试用上述指令。

[查看评论 API 文档](https://onefeedapi.com/zh/apis/xiaohongshu/notes/comments/list/?utm_source=github&utm_medium=referral&utm_campaign=agent_comments) · [核对最新报价](https://onefeedapi.com/zh/pricing/?utm_source=github&utm_medium=referral&utm_campaign=agent_comments)

### How can an agent inspect Xiaohongshu comments without fetching live data?

Run the CLI command above to inspect the schema and price. Use a note ID or URL and choose latest or popular. The inspected schema did not expose a pagination parameter. Treat the results as a sample. Require explicit approval before any billable request.

## English quick start

Start with the read-only OpenClaw preview or use the [DeepSeek Harness connector](https://github.com/onefeedapi/dsh-onefeedapi). Ask for parameters and the maximum cost without running any live queries. Configure a dedicated limited key only in a trusted client. Live calls send public query terms to OneFeedAPI and may be billed even for errors or empty results. Confirm each page, disable retries and check receipts. For Coze use private per-user Bearer credentials with both required headers. The WorkBuddy ZIP is a developer submission package.

## Offline checks

Use Python 3.12 with httpx, PyYAML and openapi-spec-validator. Run `python test_offline.py`. These tests mock network access. They do not check live billing or marketplace approval.

Contact support@onefeedapi.com

**[选择竞品监测入口](https://onefeedapi.com/zh/workflows/workbuddy-competitor-monitoring/?utm_source=github&utm_medium=referral&utm_campaign=agent-integrations&utm_content=field_note)**

要比较两个品牌，先固定平台、关键词和观察期。若一方没有返回数据，保留空缺，别把它画成零声量。

Keep a missing observation distinct from zero mentions.
