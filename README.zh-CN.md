# WorkBuddy 小红书评论分析与社媒工作流

[WorkBuddy 本地练习与验收数据 / Three saved JSON examples](workbuddy/examples/README.md)

[English](README.en.md) · [OneFeedAPI](README.md)

要判断买家在问什么，先选一篇笔记，按评论编号合并已有分页，再统计问题。在随附的背包案例中，两页共 8 行，去掉重复编号 101 和 102 后只剩 6 条，发货咨询从 4 行降为 2 条。

## 示例与结果核对

在仓库根目录运行。
```sh
node test-comments.cjs
```
打开[评论分拣示例](https://onefeedapi.github.io/agent-integrations/comment-audit/)核对虚构数据。下载 [n8n 工作流](docs/comment-audit/audit-n8n.json) 后手动执行，从 Analyze 的 Binary 标签取 CSV。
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

## 相关接口与参数

- [小红书笔记评论](https://onefeedapi.com/zh/apis/xiaohongshu/notes/comments/list/?utm_source=github&utm_medium=referral&utm_campaign=agent-integrations&utm_content=reference_zh)
- [小红书笔记搜索](https://onefeedapi.com/zh/apis/xiaohongshu/notes/search/?utm_source=github&utm_medium=referral&utm_campaign=agent-integrations&utm_content=reference_zh)
- [抖音热榜](https://onefeedapi.com/zh/apis/douyin/trends/list/?utm_source=github&utm_medium=referral&utm_campaign=agent-integrations&utm_content=reference_zh)
- [微信公众号文章列表](https://onefeedapi.com/zh/apis/wechat_mp/accounts/articles/list/?utm_source=github&utm_medium=referral&utm_campaign=agent-integrations&utm_content=reference_zh)

仅使用已授权的公开数据。样例中的记录是虚构的。实时请求可能计费，翻页前请查看单次费用并设置预算。

[免费注册并领取试用额度](https://onefeedapi.com/console/?utm_source=github&utm_medium=referral&utm_campaign=agent-integrations&utm_content=guide_zh&capability=xiaohongshu.notes.comments.list) · [查看定价](https://onefeedapi.com/zh/pricing/?utm_source=github&utm_medium=referral&utm_campaign=agent-integrations&utm_content=guide_zh)
