import sys
input = lambda: sys.stdin.readline().rstrip()

from collections import deque

n, m = map(int, input().split())
a = [list(map(int, input())) for _ in range(n)]
visited = [[0] * m for _ in range(n)]
loaf_id = 1 # 덩어리 id -> visited에 넣을 놈

dx = [-1, 1, 0, 0]
dy = [0, 0, -1, 1]

def bfs(sx, sy):
    visit_list = []
    q = deque()
    q.append((sx, sy))
    visit_list.append((sx, sy, loaf_id)) # 시작 x, y 및 덩어리 id까지 방문 list에 저장
    visited[sx][sy] = 1
    cnt = 1
    while q:
        x, y = q.popleft()
        for d in range(4):
            nx, ny = x + dx[d], y + dy[d]
            if 0 <= nx < n and 0 <= ny < m and a[nx][ny] == 0 and visited[nx][ny] == 0:
                visited[nx][ny] = 1
                cnt += 1
                q.append((nx, ny))
                visit_list.append((nx, ny, loaf_id)) # 인접 x, y 및 덩어리 id까지 방문 list에 저장
    return visit_list, cnt

for i in range(n):
    for j in range(m):
        if a[i][j] == 0 and visited[i][j] != 1:
            visit_list, cnt = bfs(i, j)
            loaf_id += 1 # 덩어리끼리는 id가 달라야하므로, +1
            #print(i, j, cnt)
            #print(visit_list)
            for x, y, l_id in visit_list: # 방문 list 안 인접 칸 방문
                for d in range(4): 
                    nx, ny = x + dx[d], y + dy[d]
                    if 0 <= nx < n and 0 <= ny < m and a[nx][ny] != 0 and cnt > 0 and visited[nx][ny] != l_id:
                        a[nx][ny] += cnt
                        visited[nx][ny] = l_id # 고유한 덩어리 id visited에 저장
            
for i in range(n):
    for j in range(m):
        print(a[i][j] % 10, end='')
    print()

#print(n, m)
#print(a)
#print(visited)
#print(visit_list)