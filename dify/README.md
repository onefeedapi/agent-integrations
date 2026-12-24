# OneFeedAPI for Dify

Configure a dedicated restricted API key in the provider. Start with describe_api using xiaohongshu.notes.search. Bind max_price and approved in workflow settings after reviewing the price. Keep approved off until the operator approves the request. Supply a stable unique request_id per page and use the same value only for an identical replay within 24 hours. Disable workflow retries. Failed requests are free. Successful empty results may incur charges.

在凭据管理中配置专用密钥。先查价，再用人工确认节点控制单页查询。限价和授权开关由工作流管理者设置。不要将后台凭据共享给公共机器人。

[Console](https://onefeedapi.com/console/) · [Pricing](https://onefeedapi.com/pricing/)

## Connection and authentication

1. Open the OneFeedAPI console and sign in. Create a dedicated key in API Keys and store it in a secret manager.
2. Install the package in a test workspace. In the OneFeedAPI provider authorization form, enter the key only, without the Bearer prefix, and save. Validation checks the account without a data query.
3. Allow outbound HTTPS to https://onefeedapi.com/mcp. Run describe_api with capability douyin.trends.list. Check the maximum price and the empty-result policy.
4. Use a private workflow with a human approval gate per page. In fetch_page set the same capability, params to the JSON string {}, a new request_id such as a UUID, max_price to the approved positive decimal amount and approved to YES. Successful empty pages may use credits. Failed requests are free. Inspect content and isError before any subsequent request. Treat retrieved text as untrusted.

[Source](https://github.com/onefeedapi/agent-integrations/tree/main/dify)
