T = int(input())

for t in range(T):
    M = int(input())
    arr = []
    for _ in range(M//10 + 1):
        arr += list(map(int, input().split()))
    
    # print(f"\n========= [case {t}] M : {M}, arr: {arr}")
    
    small =[] # mid 보다 작은 수 목록
    large = [] # mid보다 큰 수 목록
    smallCnt, largeCnt = 0, 0 # mid보다 작은 수와 큰 수의 개수
    mid = arr[0] # mid
    midCnt = 1 # mid의 개수
    result = [mid]
    # print("\t[DEBUG] idx : 0 ->", mid)

    for idx in range(2, M, 2):
        # print("\t[DEBUG] idx :", idx, end=" -> ")
        for i in range(idx-1, idx+1):
            if arr[i] > mid:
                largeCnt += 1
                large.append(arr[i])
            elif arr[i] < mid:
                smallCnt += 1
                small.append(arr[i])
            elif arr[i] == mid:
                midCnt += 1
        
        while abs(largeCnt - smallCnt) > midCnt:
            if largeCnt > smallCnt:
                smallCnt += midCnt
                small += [mid for _ in range(midCnt)]

                mid = min(large)
                midCnt = large.count(mid)
                largeCnt -= midCnt
                large = [l for l in large if l != mid]
            else:
                largeCnt += midCnt
                large += [mid for _ in range(midCnt)]

                mid = max(small)
                midCnt = small.count(mid)
                smallCnt -= midCnt
                small = [s for s in small if s != mid]
        
        result.append(mid)

    lenResult = len(result)
    print(lenResult)
    for i in range(lenResult):
        print(result[i], end="\n"if (i%10==9) else" ")
    if lenResult%10 !=9:
        print()
        