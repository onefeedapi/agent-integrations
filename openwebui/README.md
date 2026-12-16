# OneFeedAPI · 小红书互动排行

Review [the Python tool](onefeedapi.py) before importing it under Workspace → Tools. Enable it for a chat. Try the [fictional sample](../workflows/samples/rednote-posts.json) and ask the model to call rank_notes with its JSON string. The highest score is 23 at index 1. Indices start at zero.

仅处理脱敏的公开数据。工具自身不联网，聊天内容可能传给模型服务。不要粘贴密钥。按编号保留首条，无编号分别保留。缺少有效点赞或评论数的笔记不参与排行。榜单最多十条。

[Get the input format](https://onefeedapi.com/zh/apis/xiaohongshu/notes/search/?utm_source=openwebui&utm_medium=tool)
