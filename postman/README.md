# OneFeedAPI for Postman

[Download the collection](https://raw.githubusercontent.com/onefeedapi/agent-integrations/main/postman/OneFeedAPI.postman_collection.json) · [Pricing](https://onefeedapi.com/pricing/?utm_source=postman&utm_medium=guide)

导入私人工作区即可浏览 21 个平台的 253 项 GET 接口。默认跳过请求。可选参数默认关闭，按文档选择必填组合。空结果和部分失败可能收费。请勿批量运行或在共享环境保存密钥。

1. Import the JSON into a private workspace in Postman Desktop. Use a client with Vault and pm.execution.skipRequest support.
2. Browse without a key. For a paid request only, create a local Vault secret named onefeedapi restricted to onefeedapi.com. Never publish credentials.
3. Check the endpoint guide. Fill inputs, enable relevant optional fields, set local approved_operation to the exact path (e.g. /v1/douyin/trends/list), and set local usd_limit to your positive per-call USD ceiling.
4. Send once manually. Clear both variables immediately. This is a per-call guard, not a cumulative budget. Repeating the same request can bill again. Do not run in bulk.
