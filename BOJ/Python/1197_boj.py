import sys
input = lambda: sys.stdin.readline().rstrip()

v, e = map(int, input().split())
edges = [list(map(int, input().split())) for _ in range(e)]
parent = [_ for _ in range(v + 1)]

result = 0

def find(x):
    cp_x = x
    while parent[cp_x] != cp_x:
        cp_x = parent[cp_x]
    
    root = cp_x
    
    while parent[x] != root: # 경로 압축
        tmp = parent[x]
        parent[x] = root
        x = tmp
    
    return root

def union(x, y):
    x, y = find(x), find(y)

    if x != y:
        parent[y] = x

# 가중치 순으로 정렬
edges.sort(key = lambda x:x[2])

# 선택되지 않은 edge 중 최소 가중치 edge 선택
for a, b, c in edges:
    # find
    if find(a) == find(b): 
        continue # cycle
    
    # union
    union(a, b)
    result += c
    #print(a, b, c)

print(result)
#print(v, e)
#print(edges)
#print(parent)