"""Streamlit 页面：上传表格文件，展示返回结果。"""

import pandas as pd
import streamlit as st


def read_table(file):
    name = file.name.lower()
    if name.endswith((".xlsx", ".xlsm", ".xls")):
        return pd.read_excel(file)

    sep = "\t" if name.endswith((".tsv", ".txt")) else ","
    for encoding in ("utf-8-sig", "gbk"):
        file.seek(0)
        try:
            return pd.read_csv(file, sep=sep, encoding=encoding)
        except UnicodeDecodeError:
            continue
    raise ValueError("无法识别文件编码，请另存为 UTF-8 或 GBK 后重试。")


st.set_page_config(page_title="表格上传", layout="wide")
st.title("AF机器学习预测")

uploaded_file = st.file_uploader(
    "上传文件（CSV / Excel / TSV / TXT）",
    type=["csv", "xlsx", "xlsm", "xls", "tsv", "txt"],
)

if uploaded_file is not None:
    try:
        df = read_table(uploaded_file)
        st.subheader("返回结果")
        st.dataframe(df)
    except Exception as exc:
        st.error(f"读取失败：{exc}")
