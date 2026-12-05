n = int(input())

dictTree = [n, {}, []]

for _ in range(n):
    word = input() + "-"

    curTree = dictTree[1]
    for i, c in enumerate(word):
        if c in curTree:
            curTree[c][0] += 1
            if len(curTree[c][2]) < 2:
                curTree[c][2] += [word[i+1:]]

            
        else: # 없는 경우
            curTree[c] = [1, {}, [word[i+1:]]]

        curTree = curTree[c][1]
# ================== 
# print(dictTree)

# def printTree(key, t, level):
#     print(f"[level{level}]", key, ":", t[0], t[1].keys(), t[2])
#     for k in t[1]:
#         printTree(k, t[1][k], level+1)
        
            
# printTree("", dictTree, 0)
# ================== 
maxLevel = 0
maxPref = ""
maxPoint = None

def dfs(cur, pref, level):
    global maxLevel, maxPref, maxPoint
    
    if cur[0] < 2:
        return
        
    if level > maxLevel:
        maxLevel = level
        maxPref = pref
        maxPoint = cur
        
    for k in cur[1]:
        dfs(cur[1][k], pref+k, level + 1)

dfs(dictTree, "", 0)

# print("max :", maxLevel, maxPref, maxPoint)
print(maxPref + maxPoint[2][0][:-1])
print(maxPref + maxPoint[2][1][:-1])
