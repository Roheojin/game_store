import random

class baseball_game:

    def __init__(self):
        print('숫자야구 게임을 시작합니다! ')
        self.answer = []

        while len(self.answer) < 3:
            goal= random.randint(1, 9)
            if goal not in self.answer:
                self.answer.append(goal)
        

    def user_guess(self):
        self.guess=[]
        num=input('3자리 숫자를 입력해 주세요: ')
        for i in num:
            self.guess.append(int(i))

        return self.guess



    def compare(self):
        self.user_guess()
        strike_list=[]
        ball_list=[]
        strike = 0
        ball = 0

        for i in range(3):
            if self.guess[i] == self.answer[i]:
                strike += 1
                strike_list.append(self.guess[i])

            elif self.guess[i] in self.answer:
                ball += 1
                ball_list.append(self.guess[i])
                
        print(f'스트라이크: {strike}, 볼: {ball}')
            

        for num in strike_list:
            print(f'숫자 {num} 스트라이크!')

        for num in ball_list:
            print(f'숫자 {num} 볼!')


        return strike, ball

    def play_game(self):
        while True:

            strike, ball = self.compare()

            if strike == 3:
                print('정답입니다.')
                break


game = baseball_game()
game.play_game()

    