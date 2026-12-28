# Analyze RedNote comments with WorkBuddy, Dify and n8n

[WorkBuddy 本地练习与验收数据 / Three saved JSON examples](workbuddy/examples/README.md)

[简体中文](README.zh-CN.md) · [OneFeedAPI](README.md)

For a product FAQ, start with one note and combine the saved pages before labeling questions. In the backpack example, removing IDs 101 and 102 on their second appearance cuts eight rows to six and four shipping questions to two.

## Try the example and check the result

Run from the repository root.
```sh
node test-comments.cjs
```
Review the fictional [comment example](https://onefeedapi.github.io/agent-integrations/comment-audit/#en). Run the [n8n workflow](docs/comment-audit/audit-n8n.json) manually and download the CSV from Analyze → Binary.
```json
{
  "received": 8,
  "unique": 6,
  "duplicates": [
    "101",
    "102"
  ]
}
```

## Endpoint reference

- [Xiaohongshu note comments](https://onefeedapi.com/apis/xiaohongshu/notes/comments/list/?utm_source=github&utm_medium=referral&utm_campaign=agent-integrations&utm_content=reference_en)
- [Xiaohongshu note search](https://onefeedapi.com/apis/xiaohongshu/notes/search/?utm_source=github&utm_medium=referral&utm_campaign=agent-integrations&utm_content=reference_en)
- [Douyin hot search board](https://onefeedapi.com/apis/douyin/trends/list/?utm_source=github&utm_medium=referral&utm_campaign=agent-integrations&utm_content=reference_en)
- [WeChat Official Account articles](https://onefeedapi.com/apis/wechat_mp/accounts/articles/list/?utm_source=github&utm_medium=referral&utm_campaign=agent-integrations&utm_content=reference_en)

Use only public data you are authorized to process. Sample records are fictional. Live calls may incur charges. Review the price and set a budget before requesting another page.

[Sign up for trial credit](https://onefeedapi.com/en/console/?utm_source=github&utm_medium=referral&utm_campaign=agent-integrations&utm_content=guide_en&capability=xiaohongshu.notes.comments.list) · [Pricing](https://onefeedapi.com/pricing/?utm_source=github&utm_medium=referral&utm_campaign=agent-integrations&utm_content=guide_en)
