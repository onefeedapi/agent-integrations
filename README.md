# OneFeedAPI · 社媒研究智能体工具

[中文文档](https://onefeedapi.com/zh/docs/) · [MCP](https://onefeedapi.com/mcp/) · [定价](https://onefeedapi.com/zh/pricing/) · [控制台](https://onefeedapi.com/console/)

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

仅用公开关键词、账号或作品编号。不要提交客户名单、私信或密钥。查询参数会发送给 OneFeedAPI 并可能记录在用量日志中。真实请求按次计费，空结果和部分失败也可能计费。每个新页面使用独立的幂等标识，24 小时内完全相同的重放才可复用。关闭自动重试，超时先核对账本。每次限价不能代替总预算，在工作流外层设置总额和人工确认节点。技能指令不能强制阻止模型操作。切勿把共用密钥放进公开机器人。

## English quick start

Start with the read-only OpenClaw preview or use the [DeepSeek Harness connector](https://github.com/onefeedapi/dsh-onefeedapi). Ask for parameters and the maximum cost without running any live queries. Configure a dedicated limited key only in a trusted client. Live calls send public query terms to OneFeedAPI and may be billed even for errors or empty results. Confirm each page, disable retries and check receipts. For Coze use private per-user Bearer credentials with both required headers. The WorkBuddy ZIP is a developer submission package.

## Offline checks

Use Python 3.12 with httpx, PyYAML and openapi-spec-validator. Run `python test_offline.py`. These tests mock network access. They do not check live billing or marketplace approval.

Contact support@onefeedapi.com
