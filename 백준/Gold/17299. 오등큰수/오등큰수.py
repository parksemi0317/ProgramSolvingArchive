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

# =============== 등장 횟수 별로 (내림차순으로) 묶기 ===============
groupByCnt = {} # groupByCnt[등장 횟수] : 해당 등장 횟수를 가지는 인덱스 내림차순 배열
for i in range(N-1, -1, -1): 
    cnt = cntMap[arr[i]] # 등장 횟수
    if cnt in groupByCnt:
        groupByCnt[cnt].append(i)
    else:
        groupByCnt[cnt] = [i]

# =============== ===============
result = [-1 for _ in range(N)] # 결과 배열

revCntKeys = sorted(groupByCnt.keys(), reverse=True) # 등장 횟수 내림차순 정렬

visited = [-i for i in groupByCnt[revCntKeys[0]]] # 이미 방문한 인덱스 목록


for k in revCntKeys[1:]: # 각 등장 횟수에 대하여 순회 (내림 차순)
    for i in groupByCnt[k]: # 해당 등장 횟수를 갖는 인덱스에 대하여 순회

        # 이미 방문한 인덱스에 대하여 i보다 작은 최댓값 찾기
        binI = bisect_left(visited, -i)
        if binI == 0: #  없는 경우
            continue
            
        bin = -visited[binI-1]
        result[i] = arr[bin]
        
    visited += [-i for i in groupByCnt[k]] # 해당 등장 횟수에 대하여 한번에 삽입
    visited.sort() # 이분탐색을 위해 정렬
    
for i in result:
    print(i, end=" ")