N, M = map(int, input().split())

board = [list(map(int, input().split()))for _ in range(N)]

# =============== 디버깅용 출력 함수

def printBoard():
    global board
    print()
    for line in board:
        for i in line:
            print(i if i != -1 else "#", end=" ")
        print()

# ===============

# printBoard()

result = sum(line.count(0)for line in board)
# print("[DEBUG] 0개수 : ", result)
# =============== 카메라 방향 정보
one = (((0, 1),), ((1, 0),), ((-1, 0),), ((0, -1),))
two = (((0, 1), (0, -1)), ((1, 0), (-1, 0)))
three = (((-1, 0), (0, 1)), ((0, 1), (1, 0)), ((1, 0), (0, -1)), ((0, -1), (-1, 0)))
four = (((1, 0), (0, -1), (-1, 0)),
        ((0, 1), (0, -1), (-1, 0)),
        ((0, 1), (1, 0), (-1, 0)),
        ((0, 1), (1, 0), (0, -1)))
five = (((0, 1), (1, 0), (0, -1), (-1, 0)),)

see = [(), one, two, three, four, five, ()]

# ===============

def dfs(i, j, curCnt):
    global board, result, N, M
    # print("==== [DEBUG]", i, j)

    # =============== 마지막에 도달한 경우
    if i==N:
        if curCnt < result:
            result = curCnt
            
        # printBoard();
        # print("->", curCnt)
        return
    
    # =============== 
    if 1 <= board[i][j] <= 5: # 카메라인 경우 
        # print("==== [DEBUG]", i, j, board[i][j])
        
        newSets = set() # 가능한 경우의 수 찾기
        dirCases = see[board[i][j]]
        # print("[DEBUG] dirCases :", dirCases)
        
        for dirCase in dirCases: # 각 경우의 수에 대하여
            # print("[DEBUG] dirCase :", dirCase)
            new = []
            for mi, mj in dirCase:
                tmpI, tmpJ = i+mi, j+mj
                while 0<=tmpI<N and 0<=tmpJ<M:
                    if board[tmpI][tmpJ] == 0:
                        new.append((tmpI, tmpJ))
                        tmpI += mi
                        tmpJ += mj
                    elif 1<=board[tmpI][tmpJ]<=5 or board[tmpI][tmpJ] == -1:
                        tmpI += mi
                        tmpJ += mj
                    else:
                        break
            newSets.add(tuple(new))
            
        for newSet in newSets: 
            for tmpI, tmpJ in newSet:
                board[tmpI][tmpJ] = -1
            dfs(i if j != M-1 else i+1, j+1 if j != M-1 else 0, curCnt-len(newSet))
    
            for tmpI, tmpJ in newSet:
                board[tmpI][tmpJ] = 0
    else: # 카메라가 아닌 경우
        dfs(i if j != M-1 else i+1, j+1 if j != M-1 else 0, curCnt )

dfs(0, 0, result)
print(result)
            