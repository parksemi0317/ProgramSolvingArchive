import sys
input = sys.stdin.readline
DIV = 1000000007
''' ========= 값 입력 받기 ========='''
N = int(input().rstrip())

arr = list(map(int, input().rstrip().split()))
arr.sort() # 값 정렬

''' ========= 누적합 구하기 ========='''
prefixSum = [a for a in arr]
for i in range(1, N):
    prefixSum[i] += prefixSum[i-1]

''' =========  ========='''
def getSum(start, end):
    global prefixSum
    if start == 0:
        return prefixSum[end]
    return prefixSum[end] - prefixSum[start-1]

''' =========  ========='''

result = 0
for i in range(N//2):

    tmp = (getSum(N-1-i, N-1) - getSum(0, i)) 
    if (i+1) * 2 == N:
        result += (tmp * 2**i) % DIV
    else:
        result += (tmp * (2**i + 2**(N-i-2))) % DIV
    
print(result % DIV)