import streamlit as st
st.title ("性别测试模拟器")
user=st.text_input("请输入测试的对象:")
eat=st.text_input("你今天吃了吗?:")
sex=st.text_input(f"{user}的性别是:")
if sex:
   st.success(f"测试结果:{user}的性别是{sex}")



