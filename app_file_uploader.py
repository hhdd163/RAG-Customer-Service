"""
基于Streamlit完成 WEB 网页上传服务

Streamlit: WEB页面元素发生变化, 则代码重新执行一遍
"""
import time

import streamlit as st
from knowledge_base import KnowledgeBaseService

# 添加网页标题
st.title("知识库更新服务")

# session_state 就是一个字典
if "service" not in st.session_state:
    st.session_state.service = KnowledgeBaseService()

# file_uploader 文件上传控件
uploader_file = st.file_uploader(
    "请上传TXT文件",
    type=["txt"],
    accept_multiple_files=False  # False表示只接受一个文件的上传
)

if uploader_file is not None:
    # 提取文件信息
    file_name = uploader_file.name
    file_type = uploader_file.type
    file_size = uploader_file.size / 1024      # KB

    # 子标题和打印文件信息
    st.subheader(f"文件名:{file_name}")
    st.write(f"格式:{file_type} | 大小:{file_size:.2f} KB")

    # get_value -> bytes ->decode('utf-8')   获取上传的文件内容
    text = uploader_file.getvalue().decode("utf-8")

    with st.spinner("载入知识库中..."):
        time.sleep(1.5)
    result = st.session_state.service.upload_by_str(text,file_name)
    st.write(result)