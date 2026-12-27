DIV = 1000000007
''' ========= 값 입력 받기 ========='''
N = int(input())

arr = list(map(int, input().split()))
arr.sort()

# print(arr)
''' ========= 누적합 구하기 ========='''
prefixSum = [a for a in arr]
for i in range(1, N):
    prefixSum[i] += prefixSum[i-1]

# print(prefixSum)

''' =========  ========='''
def getSum(start, end):
    global prefixSum
    if start == 0:
        return prefixSum[end]
    return prefixSum[end] - prefixSum[start-1]

''' =========  ========='''

result = 0
for i in range(N-1):
    if i < N//2:
        tmp = (getSum(N-1-i, N-1) - getSum(0, i)) 
    else:
        k = N-i-2
        tmp = (getSum(N-1-k, N-1) - getSum(0, k)) 
    # print(f"[DEBUG] i:{i}, tmp:{getSum(N-1-i, N-1)} - {getSum(0, i)} * {2**i}={tmp}")
    # print(f"[DEBUG] i :{i}, tmp : {tmp} -> {tmp} * {2**i} = {tmp * 2**i}")
    result += (tmp * 2**i) % DIV
    
print(result % DIV)