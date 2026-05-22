import streamlit as st

# 앱 제목 설정
st.title("🛒 주문 금액 및 배송비 계산기")
st.markdown("정기 회원 여부와 주문 금액을 입력하시면 총금액을 계산해 드립니다.")
st.divider()  # 구분선

# 1. 사용자 입력 받기 (스트림릿 위젯 활용)
# 라디오 버튼으로 y/n 선택 유도 (잘못된 입력 방지)
member = st.radio("정기 회원입니까?", ("예 (y)", "아니오 (n)"))
total = st.number_input("주문 금액은 얼마입니까? (원)", min_value=0, value=0, step=1000)

# 2. 계산하기 버튼
if st.button("금액 계산하기"):
    # 조건에 따른 배송비 처리
    if member == "예 (y)":
        st.success("🎉 정기회원으로 배송비가 면제됩니다.")
    else:
        st.info("🚚 배송비는 3,000원이 부과됩니다.")
        total += 3000

    # 3. 최종 금액 출력 (천 단위 콤마 추가)
    st.subheader(f"💰 총 금액은 {total:,}원 입니다.")
