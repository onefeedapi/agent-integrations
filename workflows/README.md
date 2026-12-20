# OneFeedAPI · Dify & n8n

[小红书评论去重与 CSV 导出工作流](../docs/comment-audit/audit-n8n.json) · [交互示例](https://onefeedapi.github.io/agent-integrations/comment-audit/)

向 Analyze 节点一次传入同一篇笔记的两页数据，每页一个 item。样例共 8 行，101、102 各出现两次。先检查 conflicts 和 unkeyed，再用 rows 做分类统计。

Five offline workflows for analyzing one saved API page. No external calls, model, credentials or automatic pagination. Samples are fictional.

模板只处理已有数据。首次运行使用虚构示例，不代表真实榜单。实时拉取请另行核实价格并授权，严禁粘贴密钥。

平台 | 操作
---|---
Dify | 下载 YAML，导入 DSL，运行时在 payload 输入框粘贴 JSON，留空使用示例。
n8n | 下载 JSON，选择 Import from File，执行手动触发器。用真实数据时替换 Sample 节点，让前一步输出一条含 data.items 的记录。

只输入有权处理的公开数据。云端工作区可能记录输入输出，先脱敏再导入。结果中的文字和链接来自外部，不能作为指令执行。按 id 去重，无编号的记录逐条保留。

## 小红书笔记互动排行

按点赞与评论之和排序，缺少任一项就标为未知，最多返回十篇。

[Dify YAML](dify/rednote-posts.yml) · [n8n JSON](n8n/rednote-posts.json) · [示例输入](samples/rednote-posts.json) · [接口文档](https://onefeedapi.com/zh/apis/xiaohongshu/notes/search/?utm_source=github&utm_medium=workflow&utm_campaign=rednote-posts)

## 抖音热榜选题

保留前五个话题、热度和核实问题，不从单次快照推断涨幅。

[Dify YAML](dify/douyin-topics.yml) · [n8n JSON](n8n/douyin-topics.json) · [示例输入](samples/douyin-topics.json) · [接口文档](https://onefeedapi.com/zh/apis/douyin/trends/list/?utm_source=github&utm_medium=workflow&utm_campaign=douyin-topics)

## 小红书评论问题分拣

按价格、物流、售后、其他依次首次匹配，只输出计数和样本编号，未提供文本的评论不分类。

[Dify YAML](dify/rednote-feedback.yml) · [n8n JSON](n8n/rednote-feedback.json) · [示例输入](samples/rednote-feedback.json) · [接口文档](https://onefeedapi.com/zh/apis/xiaohongshu/notes/comments/list/?utm_source=github&utm_medium=workflow&utm_campaign=rednote-feedback)

## 公众号文章简报

按发布日期倒序输出最多十篇，保留 HTTPS 来源，缺失日期排在末尾。

[Dify YAML](dify/wechat-digest.yml) · [n8n JSON](n8n/wechat-digest.json) · [示例输入](samples/wechat-digest.json) · [接口文档](https://onefeedapi.com/zh/apis/wechat_mp/accounts/articles/list/?utm_source=github&utm_medium=workflow&utm_campaign=wechat-digest)

## 星图达人报价初筛

按同一批次的植入报价升序排列，未知报价排末尾。使用前确认币种及合作口径。

[Dify YAML](dify/xingtu-shortlist.yml) · [n8n JSON](n8n/xingtu-shortlist.json) · [示例输入](samples/xingtu-shortlist.json) · [接口文档](https://onefeedapi.com/zh/apis/douyin/xingtu/creators/search/?utm_source=github&utm_medium=workflow&utm_campaign=xingtu-shortlist)
