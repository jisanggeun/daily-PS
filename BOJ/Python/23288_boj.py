import sys
input = lambda: sys.stdin.readline().rstrip()

from collections import deque

# 여기부터 코드
n, m, k  = map(int, input().split())
map_info = [list(map(int, input().split())) for _ in range(n)]
dx = [0, 1, 0, -1]
dy = [1, 0, -1, 0]

dice = [3, 5, 4, 2, 1, 6] # east, south, west, north, top, bottom

def dice_cal(dice, direct): # east, south, west, north (clock cycle)
    if direct == 0: # east -> 남 북 안바뀜 / 위 아래 -> 동 서 / 동 서 -> 아래 위
        dice[5], dice[4], dice[0], dice[2] = dice[0], dice[2], dice[4], dice[5]
    elif direct == 1: # south -> 동 서 안바뀜 / 위 아래 -> 남 북 / 남 북 -> 아래 위
        dice[5], dice[4], dice[1], dice[3] = dice[1], dice[3], dice[4], dice[5]
    elif direct == 2: # west -> 남 북 안바뀜 / 위 아래 -> 서 동 / 동 서 -> 위 아래
        dice[4], dice[5], dice[2], dice[0] = dice[0], dice[2], dice[4], dice[5]
    else: # north -> 동 서 안바뀜 / 위 아래 -> 북 남 / 남 북 -> 위 아래
        dice[4], dice[5], dice[3], dice[1] = dice[1], dice[3], dice[4], dice[5]

def bfs(start_x, start_y):
    cnt = 1
    visited = [[-1] * m for _ in range(n)]
    visited[start_x][start_y] = 0
    q = deque([(start_x, start_y)])

    while q:
        x, y = q.popleft()
        for d in range(4):
            nx, ny = x + dx[d], y + dy[d]
            if 0 <= nx < n and 0 <= ny < m and visited[nx][ny] == -1:
                if map_info[nx][ny] == map_info[start_x][start_y]:  
                    visited[nx][ny] = 0
                    cnt += 1
                    q.append((nx, ny))

    return cnt

cur_x, cur_y = 0, 0
direct, point = 0, 0

for i in range(k):
    
    if i == 0: 
        dice_cal(dice, direct)
    elif i != 0:
        if dice[5] > map_info[cur_x][cur_y]:
            direct = (direct + 1) % 4
        elif dice[5] < map_info[cur_x][cur_y]:
            direct = (direct + 3) % 4
        nx, ny = cur_x + dx[direct], cur_y + dy[direct] 
        if not(0 <= nx < n and 0 <= ny < m):
            direct = (direct + 2) % 4
    
        dice_cal(dice, direct)
    nx, ny = cur_x + dx[direct], cur_y + dy[direct] 

    cnt = bfs(nx, ny)
    point += cnt * map_info[nx][ny]

    cur_x, cur_y = nx, ny

print(point)

#cnt = bfs(0, 1)

#print(n, m, k)
#print(map_info)
#print(cnt)