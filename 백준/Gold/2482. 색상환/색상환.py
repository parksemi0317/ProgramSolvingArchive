DIV = 1000000003

N = int(input())
K = int(input())

# dp[0][i][0][j] : 첫번째 색 미선택, i+1번째 숫자 미선택, j개의 색상 선택
# dp[0][i][1][j] : 첫번째 색 미선택, i+1번째 숫자 선택, j개의 색상 선택
# dp[1][i][0][j] : 첫번째 색 선택, i+1번째 숫자 미선택, j개의 색상 선택
# dp[1][i][1][j] : 첫번째 색 선택, i+1번째 숫자 선택, j개의 색상 선택
dp = [[[{} for _ in range(2)] for i in range(N)] for _ in range(2)] #경우의 수

# 첫번째 색상을 선택한 경우와 첫번째 색상을 선택하지 않은 경우
dp[0][0][0][0] = dp[1][0][1][1] = 1

for i in range(1, N):
    prevI = i-1
    for isSelectedFirst in range(2):
        

        prevUnselectedJ = dp[isSelectedFirst][prevI][0].keys()
        prevSelectedJ = dp[isSelectedFirst][prevI][1].keys()

        for prevJ in prevUnselectedJ: # 저번꺼 미선택
            if prevJ + (N-1-prevJ) < K: # 뒤에꺼를 다 선택해도 K개가 안되는 경우 continue
                continue
            
            # 이번꺼도 미선택
            if prevJ in dp[isSelectedFirst][i][0]:
                dp[isSelectedFirst][i][0][prevJ] += dp[isSelectedFirst][prevI][0][prevJ] % DIV
            else:
                dp[isSelectedFirst][i][0][prevJ] = dp[isSelectedFirst][prevI][0][prevJ] % DIV
         
        for prevJ in prevUnselectedJ: # 저번꺼 미선택
            if prevJ >= K: # 이미 K개 선택 다한 경우 continue
                continue
                
            # 이번꺼는 선택
            if prevJ+1 in dp[isSelectedFirst][i][1]:
                dp[isSelectedFirst][i][1][prevJ+1] += dp[isSelectedFirst][prevI][0][prevJ] % DIV
            else:
                dp[isSelectedFirst][i][1][prevJ+1] = dp[isSelectedFirst][prevI][0][prevJ] % DIV
            
        
        for prevJ in prevSelectedJ: # 저번꺼 선택
            if prevJ + (N-1-prevJ) < K: # 뒤에꺼를 다 선택해도 K개가 안되는 경우 continue
                continue
            
            # 이번꺼 미선택
            if prevJ in dp[isSelectedFirst][i][0]:
                dp[isSelectedFirst][i][0][prevJ] += dp[isSelectedFirst][prevI][1][prevJ] % DIV
            else:
                dp[isSelectedFirst][i][0][prevJ] = dp[isSelectedFirst][prevI][1][prevJ] % DIV

result = 0
if K in dp[0][N-1][1]:
    result += dp[0][N-1][1][K]
if K in dp[0][N-1][0]:
    result += dp[0][N-1][0][K]
if K in dp[1][N-1][0]:
    result += dp[1][N-1][0][K]
print(result % DIV)
