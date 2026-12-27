import math
''' ======= 주요 상수 초기화 ======= '''
DIV = 10007

PAIR_SIZE = 4
SHAPE_CNT = 13
DECK_SIZE = PAIR_SIZE * SHAPE_CNT

''' ======= 값 입력 받기 ======= '''
N = int(input())
# print("[DEBUG] N :", N)
''' =======  ======= '''
def getCase(pairCnt,randCnt):
    pairCase = math.comb(SHAPE_CNT, pairCnt) % DIV;
    randCase = math.comb(DECK_SIZE - pairCnt * PAIR_SIZE, randCnt) % DIV;
    # print(f"[DEBUG] pairCnt:{pairCnt}, randCnt:{randCnt} -> {pairCase * randCase%DIV}")
    return pairCase * randCase % DIV

''' =======  ======= '''
result = 0
isAdd = True
for pair in range(1, N//PAIR_SIZE+1):
    # print("[DEBUG] pair :", pair)
    if isAdd:
        result += getCase(pair, N-pair*PAIR_SIZE)
    else:
        result -= getCase(pair, N-pair*PAIR_SIZE)
    isAdd = not isAdd
print(result % DIV)