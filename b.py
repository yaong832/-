import random as r

print('업다운 게임')
print('='*50)

number = r.randint(1, 99)

low = 1
high = 99
chance = 10

while chance > 0:
    print('생각한 숫자를 입력하세요: ("1~99")')
    answer = int(input())

    if answer == number:
        print('정답입니다')
        break
    elif answer > number:
        print('다운')
        print('남은 기회:',chance - 1)
        chance = chance - 1
    elif answer < number:
        print('업')
        print('남은 기회:',chance - 1)
        chance = chance - 1

if answer != number:
    print('실패하셨습니다. 정답: ', number)
