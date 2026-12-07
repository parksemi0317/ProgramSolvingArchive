import sys
input = sys.stdin.readline

T = int(input())

for _ in range(T):
    F = int(input())
    
    nameToIdx = {} # nameToIdx[이름] : idx
    idxCnt = 0
    disjointSet = [] # disjointSet을 구하기 위한 배열
    setSize = [] # 해당 값을 root로 가지는 집합의 사이즈

    # DisjointSet Root구하는 함수
    def getRoot(i):
        global disjointSet

        if disjointSet[i] == i:
            return i
        
        disjointSet[i] = getRoot(disjointSet[i])
        
        return disjointSet[i]
        
    
    for _ in range(F):
        names = input().split() # 친구 2명 입력 받기
        # print("======== [DEBUG] names :", names)
        idxAndRoot = []
        for name in names: # idx를 배정받지 못한 경우 배정하기
            if name not in nameToIdx:
                nameToIdx[name] = idxCnt
                disjointSet.append(idxCnt)
                setSize.append(1)
                idxCnt += 1
        
        # print("[DEBUG] nameToIdx :", nameToIdx)
        # print("[DEBUG] disjointSet :", disjointSet)
        # print("[DEBUG] setSize :", setSize)
        
        
        idxs = [nameToIdx[name] for name in names]
        
        roots = [getRoot(i) for i in idxs]
        if roots[0] == roots[1]:
            print(setSize[roots[0]])
        else:
            roots.sort()
            disjointSet[roots[1]] = roots[0]
            setSize[roots[0]] += setSize[roots[1]]
            setSize[roots[1]] = 0

            print(setSize[roots[0]])