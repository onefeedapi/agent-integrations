import json
import sys
from pathlib import Path
import streamlit as st

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "openwebui"))
from onefeedapi import Tools

st.set_page_config(page_title="OneFeedAPI | Engagement lab", page_icon="📊")
st.caption("OneFeedAPI   /   XIAOHONGSHU")
st.title("小红书笔记互动排行")
st.write("按点赞数与评论数之和比较单页笔记。默认展示虚构样本，不调用实时接口。")
st.info("只输入已脱敏的公开数据。文本会发送到应用服务器，请勿粘贴密钥。")
sample = (root / "workflows/samples/rednote-posts.json").read_text(encoding="utf-8")
payload = st.text_area("搜索响应 JSON · data.items", sample, height=180, max_chars=500000)
try:
    report = json.loads(Tools().rank_notes(payload))
except (ValueError, RecursionError):
    st.error("无法分析，请检查 JSON 格式、响应状态和 data.items 数组。")
    st.stop()
for c, key, label in zip(st.columns(3), ("records", "duplicates", "missing"), ("输入笔记", "重复编号", "指标不完整")):
    c.metric(label, report[key])
if report["ranked"]:
    st.bar_chart(
                 [{"序号":str(r["index"]), "互动量":r["engagement"]} for r in report["ranked"]],
                 x="序号", y="互动量", sort=False)
    st.table(report["ranked"])
else:
    st.warning("没有可排名的笔记。")
st.caption("index 从 0 开始。每个编号仅保留第一条，缺少有效指标时跳过，最多展示前十名。")
st.link_button("查看搜索接口与价格", "https://onefeedapi.com/zh/apis/xiaohongshu/notes/search/?utm_source=streamlit&utm_medium=demo")
