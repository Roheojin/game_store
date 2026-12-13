import time
import random

# 1. 초기 주식 데이터 설정 (종목명: 초기 가격)
stocks = {
    "삼성전자": 75000,
    "SK하이닉스": 180000,
    "NAVER": 190000,
    "카카오": 50000
}

print("📈 실시간 가상 주가 변동 프로그램 시작 (10초마다 업데이트)")
print("정지하려면 Ctrl + C를 누르세요.\n")

try:
    while True:
        # 현재 시간 출력
        print(f"⏱️ 현재 시간: {time.strftime('%H:%M:%S')}")

        # 각 종목별로 주가 변동 계산
        for stock, price in stocks.items():
            # -2%(-0.02)에서 +2%(+0.02) 사이의 랜덤 변동률 생성
            change_percent = random.uniform(-0.02, 0.02)

            # 새로운 주가 계산 (원 단위이므로 정수형 변환)
            new_price = int(price * (1 + change_percent))
            stocks[stock] = new_price  # 변경된 가격 업데이트

            # 주가 등락에 따른 기호 및 색상 텍스트 설정
            if change_percent > 0:
                arrow = "▲"
            elif change_percent < 0:
                arrow = "▼"
            else:
                arrow = "─"

            # 결과 출력 (천 단위 콤마 추가 및 소수점 2자리 제한)
            print(f"  [{stock}] {new_price:,}원 ({arrow} {change_percent * 100:+.2f}%)")

        print("─" * 40)

        # 10초 동안 프로그램 대기
        time.sleep(10)

except KeyboardInterrupt:
    print("\n👋 프로그램을 종료합니다.")