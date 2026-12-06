
# =============== 값 입력 받기 ===============
N = int(input())
arr = list(map(int, input().split()))

# =============== 등장 횟수 세기 ===============
cntMap = {} #  값별 등장 횟수 (cntMap[값] : 등장 횟수)
for i in range(N):
    num = arr[i]
    if num in cntMap:
        cntMap[num] += 1
    else:
        cntMap[num] = 1

# =============== stack 구조 활용
result = [-1 for _ in range(N)]
s = [0]
for i in range(1, N):
    if s:
        while s and cntMap[arr[s[-1]]] < cntMap[arr[i]]:
            prevI = s[-1]
            result[prevI] = arr[i]
            del s[-1]
        s.append(i)
for i in result:
    print(i, end=" ")
            
    