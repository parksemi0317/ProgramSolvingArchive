import math
''' ======= 주요 상수 초기화 ======= '''
DIV = 10007

PAIR_SIZE = 4
SHAPE_CNT = 13
DECK_SIZE = PAIR_SIZE * SHAPE_CNT

''' ======= 값 입력 받기 ======= '''
N = int(input())
# print("[DEBUG] N :", N)
''' ======= pairCnt개의 포카드 쌍과 임의의 randCnt개의 카드를 뽑는 경우의 수 ======= '''
def getCase(pairCnt,randCnt):
    pairCase = math.comb(SHAPE_CNT, pairCnt) % DIV # 포카드 조합 수 
    randCase = math.comb(DECK_SIZE - pairCnt * PAIR_SIZE, randCnt) % DIV # 임의의 카드 조합 수
    return pairCase * randCase % DIV 

''' ======= solution ======= '''
result = 0
isAdd = True
for pair in range(1, N//PAIR_SIZE+1):
    # print("[DEBUG] pair :", pair)
    if isAdd:
        result += getCase(pair, N-pair*PAIR_SIZE)
    else:
        result -= getCase(pair, N-pair*PAIR_SIZE)
    isAdd = not isAdd # 덧셈과 뺄셈을 번갈아 가며 진행
print(result % DIV)