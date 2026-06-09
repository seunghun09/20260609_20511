import streamlit as st
import pandas as pd

# 웹 페이지 설정
st.set_page_config(page_title="고객 쿠폰 발급 시스템", page_icon="🎁", layout="centered")

# 앱 제목 및 설명
st.title("🎁 고객 쿠폰 발급 시스템")
st.write("고객들의 누적 구매 횟수를 바탕으로 VIP 할인 쿠폰을 자동으로 판별하고 발급합니다.")

# 1. 리스트(List): 고객 명단 및 정보 저장 (기존과 동일)
customers = [
    {"name": "김철수", "purchases": 5},
    {"name": "이영희", "purchases": 12},
    {"name": "박지민", "purchases": 2},
    {"name": "최동훈", "purchases": 20}
]

# 스트림릿의 표(DataFrame) 기능을 활용해 고객 명단을 화면에 깔끔하게 출력
st.subheader("📋 현재 등록된 전체 고객 명단")
df = pd.DataFrame(customers)
df.columns = ["고객 이름", "누적 구매 횟수"]  # 보기 좋게 컬럼명 변경
st.dataframe(df, use_container_width=True)

# 쿠폰 발급 버튼 생성
if st.button("✨ 쿠폰 발급 및 현황 조회 시작", type="primary"):
    
    st.divider() # 구분선
    st.subheader("⚙️ 실시간 쿠폰 발급 진행 현황")
    
    # 쿠폰을 받은 고객의 이름을 저장할 빈 리스트 (기존과 동일)
    coupon_receivers = []

    # 2. 반복문(For Loop): 고객 명단을 처음부터 끝까지 하나씩 확인 (기존과 동일)
    for customer in customers:
        
        # 3. 조건문(If-Else): 구매 횟수가 10회 이상인지 판별 (기존과 동일)
        if customer["purchases"] >= 10:
            # 조건 충족 시 초록색 알림창(success)으로 시각화
            st.success(f"**{customer['name']}**님께 VIP 50% 할인 쿠폰이 발급되었습니다!")
            # 조건에 맞는 고객을 쿠폰 수령자 리스트에 추가
            coupon_receivers.append(customer["name"]) 
        else:
            # 10회 미만인 경우 남은 횟수를 파란색 알림창(info)으로 안내
            needed_purchases = 10 - customer["purchases"]
            st.info(f"**{customer['name']}**님, 앞으로 **{needed_purchases}번** 더 구매하시면 VIP 쿠폰이 발급됩니다.")

    # 결과 출력
    st.divider()
    st.subheader("🎯 최종 VIP 쿠폰 발급자 명단")
    
    # 발급자가 있으면 이름을 나열하고, 없으면 안내 메시지 출력
    if coupon_receivers:
        # 리스트 요소들을 쉼표(,)로 연결하여 문자열로 출력
        receivers_str = ", ".join(coupon_receivers)
        st.balloons() # 축하 효과 애니메이션
        st.markdown(f"🎉 **오늘의 VIP 쿠폰 수령자:** `{receivers_str}`")
    else:
        st.write("아직 조건(10회 이상)을 만족한 VIP 고객이 없습니다.")