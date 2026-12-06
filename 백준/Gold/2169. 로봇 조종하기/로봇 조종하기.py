
VISITED = -999
MIN = -(10 ** 9)

# ============ 값 입력 받기 ============
N, M = map(int, input().split())
board = []
for _ in range(N):
    board.append((list(map(int, input().split()))))

# ============ DP로 각 위치로 이동하는 최댓값 찾기 ============

# 0, 0에서 시작해 i가 0인 위치로 이동하는 경우
for j in range(1, M):
    board[0][j] = board[0][j-1] + board[0][j]

# 밑으로 내려가며 확인
for i in range(1, N):
    down = [MIN for _ in range(M)] # 위에서 내려오는 경우
    right = [MIN for _ in range(M)] # 왼쪽에서 오른쪽으로 오는 경우
    left = [MIN for _ in range(M)] # 오른쪽에서 왼쪽으로 오는 경우

    for j in range(M):
        left[j] = right[j] = down[j] = board[i][j] + board[i-1][j]
    
    for j in range(1, M):
        right[j] = max(right[j], right[j-1] + board[i][j])
    for j in range(M-2, -1, -1):
        left[j] = max(left[j], left[j+1] + board[i][j])
    
    for j in range(M):
        board[i][j] = max(down[j], right[j], left[j])

# 결과 출력
print(board[N-1][M-1])