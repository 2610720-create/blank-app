import streamlit as st

st.title("🔢 스마트 구구단 앱")

# 사이드바에서 사용자의 입력 받기
dan = st.sidebar.selectbox("보고 싶은 단을 선택하세요", list(range(2, 10)))

st.subheader(f"🎯 선택하신 {dan}단 결과입니다.")

# 선택된 단만 출력
for j in range(1, 10):
    st.write(f"{dan} × {j} = {dan * j}")
