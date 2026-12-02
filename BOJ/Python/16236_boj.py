import sys
input = lambda: sys.stdin.readline().rstrip()

from collections import deque

n = int(input())
map_state = [list(map(int, input().split())) for _ in range(n)]

dx = [-1, 1, 0, 0]
dy = [0, 0, -1, 1]

for i in range(n):
    for j in range(n):
        if map_state[i][j] == 9:
            init_x , init_y = i, j
            map_state[i][j] = 0

weight = 2

def bfs(start_x, start_y):
    dist = [[-1] * n for _ in range(n)]
    dist[start_x][start_y] = 0
    q = deque([(start_x, start_y)])

    while q:
        x, y = q.popleft()
        for d in range(4):
            nx, ny = x + dx[d], y + dy[d]
            
            if 0 <= nx < n and 0 <= ny < n and dist[nx][ny] == -1: # 범위 안이고 아직 안 간 칸
                if map_state[nx][ny] > weight:
                    continue
                dist[nx][ny] = dist[x][y] + 1
                q.append((nx, ny))
    return dist

cur_x, cur_y = init_x, init_y
time, eat = 0, 0

while True:
    dist = bfs(cur_x, cur_y)
    best = 9999
    for i in range(n):
        for j in range(n):
            if 0 < map_state[i][j] < weight and dist[i][j] != -1:
                if dist[i][j] < best:
                    best = dist[i][j]
                    save_x, save_y = i, j
    if best == 9999:
        break
    time += best
    cur_x, cur_y = save_x, save_y 
    map_state[cur_x][cur_y] = 0
    eat += 1
    if eat == weight:
        weight += 1
        eat = 0

print(time)
