import sys
input = lambda: sys.stdin.readline().rstrip()

from collections import deque

a = [list(map(int, input().split())) for _ in range(3)]

start = 0 # 초기 판을 1차원 형태로 만들기
for i in range(3):
    for j in range(3):
        if a[i][j] == 0:
            start = 9 + start * 10 # 0 -> 9로 그래야 자리를 만들 수 있음
        else:
            start = a[i][j] + start * 10

dx = [-1, 1, 0, 0]
dy = [0, 0, -1, 1]

visited = {start : 0} # dict 형태로 모양, 횟수 저장

def bfs(start):
    q = deque()
    q.append(start)

    while q:
        now = q.popleft()
        str_now = str(now)
        for i in range(9):
            if str_now[i] == '9': # 0이면 2차원에서 좌표 계산
                x, y = i // 3, i % 3
        
        for d in range(4):
            nx, ny = x + dx[d], y + dy[d]
            if 0 <= nx < 3 and 0 <= ny < 3:
                str_after = list(str_now)
                k, nk = 3 * x + y, 3 * nx + ny
                str_after[k], str_after[nk] = str_after[nk], str_after[k] # 좌표 계산 후 swap
                after = int(''.join(str_after))

                if after not in visited:
                    visited[after] = visited[now] + 1
                    q.append(after)

goal = 123456789

#print(a)
#print(start)
#print(visited)
bfs(start)

if goal in visited:
    print(visited[goal])
else:
    print(-1)

