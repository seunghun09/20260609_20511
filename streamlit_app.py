import streamlit as st

st.title("🎈 My new app")
st.write(
    "Let's start building! For help and inspiration, head over to [docs.streamlit.io](https://docs.streamlit.io/)."
)
# 1. 리스트(List): 고객 명단 및 정보 저장
customers = [
    {"name": "김철수", "purchases": 5},
    {"name": "이영희", "purchases": 12},
    {"name": "박지민", "purchases": 2},
    {"name": "최동훈", "purchases": 20}
]

# 쿠폰을 받은 고객의 이름을 저장할 빈 리스트
coupon_receivers = []

print("--- 🎁 쿠폰 발급 현황 ---")

# 2. 반복문(For Loop): 고객 명단을 처음부터 끝까지 하나씩 확인
for customer in customers:
    
    # 3. 조건문(If-Else): 구매 횟수가 10회 이상인지 판별
    if customer["purchases"] >= 10:
        print(f"{customer['name']}님께 VIP 50% 할인 쿠폰이 발급되었습니다!")
        # 조건에 맞는 고객을 쿠폰 수령자 리스트에 추가
        coupon_receivers.append(customer["name"]) 
    else:
        # 10회 미만인 경우 남은 횟수 안내
        needed_purchases = 10 - customer["purchases"]
        print(f"{customer['name']}님, 앞으로 {needed_purchases}번 더 구매하시면 VIP 쿠폰이 발급됩니다.")

# 결과 출력
print("\n--- 📋 최종 VIP 쿠폰 발급자 명단 ---")
print(coupon_receivers)