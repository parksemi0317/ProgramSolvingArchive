from collections import deque
INF = 10 ** 8

''' ======= 값 입력 받기 ======='''
N, M, K = map(int, input().split())
board = []

for _ in range(N):
    board.append(list(map(int, input())))

''' ======= DEBUG ======='''
# print(f"[DEBUG] {N} {M} {K}")
# print("[DEBUG] board :")
# for line in board:
#     print(" ", line)
# print()

''' ======= 값 초기화 ======='''
# dp[i][j][l] : (i, j)에 벽을 l번 부순 채로 이동할 수 있는 최소 횟수
dp = [ [[INF for _ in range (K+1)] for _ in range(M)]for _ in range(N) ]
q = deque([(0, 0, 0, 1)])

while q:
    i, j, l, t = q.popleft()

    if dp[i][j][l] <= t:
        continue
    dp[i][j][l] = t

    for mi, mj in ((0, 1), (1, 0), (0, -1), (-1, 0)):
        newi, newj = i+mi, j+mj

        if 0<=newi<N and 0<=newj<M:
            if board[newi][newj] == 0:
                if dp[newi][newj][l] > t+1:
                    q.append((newi, newj, l, t+1))
                    # dp[newi][newj][l] = t+1
            elif l < K:
                if dp[newi][newj][l+1] > t+1:
                    q.append((newi, newj, l+1, t+1))
                    # dp[newi][newj][l+1] = t+1
# for k in range(K+1):
#     print(f"[DEBUG] dp[{k}] :")
#     for i in range(N):
#         for j in range(M):
#             print(dp[i][j][k] if dp[i][j][k]<INF else "INF",  end=" ")
#         print()
#     print()

result = min(dp[N-1][M-1])

print(result if result < INF else -1)