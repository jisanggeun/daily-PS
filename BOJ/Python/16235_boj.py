import sys
input = lambda: sys.stdin.readline().rstrip()

n, m, k = list(map(int, input().split()))
a = [list([v, 5] for v in map(int, input().split())) for _ in range(n)]
tree_info = [list(map(int, input().split())) + [0, 1] for _ in range(m)]

dx = [-1, -1, -1, 0, 0, 1, 1, 1]
dy = [-1, 0, 1, -1, 1, -1, 0, 1]

for year in range(k):
    tree_info = [[x, y, a, s, cnt] for x, y, a, s, cnt in tree_info if s != -1] # 죽은 나무 list에서 빼기
    tree_info.sort(key = lambda t: (t[2], t[0], t[1])) # 나이 적은 순으로 정렬 (그 다음 x -> y)
    
    merged =[]

    for v in tree_info:
        if len(merged) > 0 and merged[-1][0] == v[0] and merged[-1][1] == v[1] and merged[-1][2] == v[2]:
            merged[-1][4] += v[4]
        else:
            merged.append(v)
    tree_info = merged

    for s in range(4): 
        for num in range(len(tree_info)):
            x, y, age, status, cnt = tree_info[num]
            if s == 0: # spring
                if a[x - 1][y - 1][1] >= age * cnt: # 전체가 양분 다 먹을 수 있음 
                    a[x - 1][y - 1][1] -= age * cnt # 나이만큼 양분 먹기
                    tree_info[num][2] = age + 1
                else:
                    can_eat = a[x - 1][y - 1][1] // age 
                    if can_eat: # 일부만 양분 먹을 수 있음
                        a[x - 1][y - 1][1] -= age * can_eat
                        tree_info[num][2] = age + 1
                        tree_info[num][4] = can_eat
                        tree_info.append([x, y, age, 1, cnt - can_eat]) # 양분 못먹은 나무 list에 추가
                    elif can_eat == 0: # 아예 못먹음
                        tree_info[num][3] = 1 # 죽음
            elif s == 1: # summer
                x, y, age, status, cnt = tree_info[num]
                if status == 1:
                    a[x - 1][y - 1][1] += (age // 2) * cnt
                    tree_info[num][3] = -1 # 제외
                elif status == -1:
                    continue
            elif s == 2: # fall
                x, y, age, status, cnt = tree_info[num]
                if status == -1:
                    continue
                else:
                    if age % 5 == 0:
                        # 번식
                        for d in range(8):
                            nx, ny = x + dx[d] - 1, y + dy[d] - 1
                            if 0 <= nx < n and 0 <= ny < n:
                                # 나이 1인 나무 생성
                                tree_info.append([nx + 1, ny + 1, 1, 0, cnt])
            elif s == 3: # winter
                for i in range(n):
                    for j in range(n):
                        a[i][j][1] += a[i][j][0]
                break    
result = 0

for num in range(len(tree_info)):
    if tree_info[num][3] == 0:
        result += tree_info[num][4]

print(result)
#print(a)
#print(tree_info)