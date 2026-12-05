n = int(input())

# ================== tree 생성

# dict를 사용한 tree
dictTree = [n, {}, []] # 개수, child node(dict), 해당 패턴을 가지는 가장 앞에 나온 2개의 단어 (prefix제외)

for _ in range(n):
    word = input() + "-"

    curTree = dictTree[1]
    for i, c in enumerate(word):
        if c in curTree: # 이미 tree에 node가 있는 경우
            curTree[c][0] += 1 # 개수 + 1
            if len(curTree[c][2]) < 2: # 아직 해당 패턴이 2번 안나온 경우
                curTree[c][2] += [word[i+1:]]

            
        else: # 없는 경우
            curTree[c] = [1, {}, [word[i+1:]]]

        curTree = curTree[c][1] # 다음 node로 이동

# ================== 최대 길이의 prefix를 가지는 위치 찾기

maxLevel = 0
maxPref = ""
maxPoint = None

def dfs(cur, pref, level):
    global maxLevel, maxPref, maxPoint
    
    if cur[0] < 2: # 2개 이상인 경우만
        return
        
    if level > maxLevel:
        maxLevel = level
        maxPref = pref
        maxPoint = cur
        
    for k in cur[1]:
        dfs(cur[1][k], pref+k, level + 1)

dfs(dictTree, "", 0)

print(maxPref + maxPoint[2][0][:-1]) # 첫번째로 나온 값
print(maxPref + maxPoint[2][1][:-1]) # 두번째로 나온 값
