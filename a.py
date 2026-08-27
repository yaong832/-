import random as r

print('가위 바위 보 게임')
print('-'*50)

com = r.choice(['가위', '바위', '보'])

print('가위 바위 보 중 하나를 입력하세요')
player = input("플레이어: ")

if player == '가위' and com == '보':
    print('컴퓨터 :', com)
    print('플레이어 :', player)
    print('플레이어 승리!')

elif player == '가위' and com == '바위':
    print('컴퓨터 :', com)
    print('플레이어 :', player)
    print('컴퓨터 승리!')

elif player == '가위' and com == '가위':
    print('컴퓨터 :', com)
    print('플레이어 :', player)
    print('무승부입니다.')

elif player == '바위' and com == '보':
    print('컴퓨터 :', com)
    print('플레이어 :', player)
    print('컴퓨터 승리!')

elif player == '바위' and com == '바위':
    print('컴퓨터 :', com)
    print('플레이어 :', player)
    print('무승부입니다.')

elif player == '바위' and com == '가위':
    print('컴퓨터 :', com)
    print('플레이어 :', player)
    print('플레이어 승리!')

elif player == '보' and com == '보':
    print('컴퓨터 :', com)
    print('플레이어 :', player)
    print('무승부입니다.')

elif player == '보' and com == '바위':
    print('컴퓨터 :', com)
    print('플레이어 :', player)
    print('플레이어 승리!')

elif player == '보' and com == '가위':
    print('컴퓨터 :', com)
    print('플레이어 :', player)
    print('컴퓨터 승리!')

else:
    print('가위, 바위, 보 중에서 입력해주세요.')
