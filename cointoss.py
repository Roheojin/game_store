class cointoss:
    def __init__(self):
        self.result = None
        self.cointoss_win = 0
        self.cointoss_lose = 0

    def flip(self):
        import random
        while True:
            self.result = random.choice(['앞', '뒤'])
            user = input("앞, 뒤 중 하나를 선택하세요 (0 입력 시 초기 화면으로): ")
            if user == '0':
                break
            if user not in ['앞', '뒤']:
                print("잘못된 입력입니다. '앞' 또는 '뒤'를 입력해주세요.")
                continue
            if user == self.result:
                print(f"맞췄습니다! {self.result}")
                self.cointoss_win += 1
            else:
                print(f"틀렸습니다. 정답은 {self.result}입니다.")
                self.cointoss_lose += 1
            print()
            print(f"현재 기록: {self.cointoss_win}승 {self.cointoss_lose}패")


game = cointoss()
game.flip()
