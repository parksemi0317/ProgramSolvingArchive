
VISITED = -999
MIN = -(10 ** 9)

N, M = map(int, input().split())
board = []
for _ in range(N):
    board.append((list(map(int, input().split()))))

# print("=== [DEBUG] inital ===")
# for line in board:
#     for i in line:
#         print(i, end=" ")
#     print()
# print()

for j in range(1, M):
    board[0][j] = board[0][j-1] + board[0][j]

for i in range(1, N):
    down = [MIN for _ in range(M)]
    right = [MIN for _ in range(M)]
    left = [MIN for _ in range(M)]
    # print("\n[DEBUG] i :", i)
    for j in range(M):
        left[j] = right[j] = down[j] = board[i][j] + board[i-1][j]
    
    for j in range(1, M):
        right[j] = max(right[j], right[j-1] + board[i][j])
    for j in range(M-2, -1, -1):
        left[j] = max(left[j], left[j+1] + board[i][j])
    
    # print(down)
    # print(right)
    # print(left)
    for j in range(M):
        board[i][j] = max(down[j], right[j], left[j])
    # print("->", board[i])

# print("\n=== [DEBUG] final ===")
# for line in board:
#     for i in line:
#         print(i, end=" ")
#     print()
print(board[N-1][M-1])