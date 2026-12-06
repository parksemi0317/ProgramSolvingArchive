from bisect import bisect_left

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
# print("[DEBUG] cntMap :", cntMap)

# =============== 등장 횟수 별로 (내림차순으로) 묶기 ===============
groupByCnt = {} # groupByCnt[등장 횟수] : 해당 등장 횟수를 가지는 인덱스 내림차순 배열
for i in range(N-1, -1, -1): 
    cnt = cntMap[arr[i]] # 등장 횟수
    if cnt in groupByCnt:
        groupByCnt[cnt].append(i)
    else:
        groupByCnt[cnt] = [i]

# print("[DEBUG] groupByCnt :", groupByCnt)

# =============== ===============
revCntKeys = sorted(groupByCnt.keys(), reverse=True) # 등장 횟수 내림차순 정렬
# print("[DEBUG] revCntKeys :", revCntKeys) 

result = [-1 for _ in range(N)] # 결과 배열

visited = [-i for i in groupByCnt[revCntKeys[0]]]


for k in revCntKeys[1:]:
    # print("[DEBUG] k :", k, "visited :", visited)
    for i in groupByCnt[k]:
        # print("\t[DEBUG] i :", i, end=" ")
        binI = bisect_left(visited, -i)
        # print("-> binI :", binI)
        if binI == 0:
            continue
        bin = -visited[binI-1]
        result[i] = arr[bin]
        
    visited += [-i for i in groupByCnt[k]]
    visited.sort()
    
for i in result:
    print(i, end=" ")