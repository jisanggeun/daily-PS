import sys
input = lambda: sys.stdin.readline().rstrip()

from collections import deque

n, m = map(int, input().split())
a = [list(map(int, input().split())) for _ in range(n)]

dx = [-1, 1, 0, 0]
dy = [0, 0, -1, 1]
result = 0 

def grouping(start_x, start_y, main_b):
    size, cnt = 1, 0
    visited[start_x][start_y] = 1
    q = deque([(start_x, start_y)])
    
    while q:
        x, y = q.popleft()
        for d in range(4):
            nx, ny = x + dx[d], y + dy[d]
            if 0 <= nx < n and 0 <= ny < n and (a[nx][ny] == main_b or a[nx][ny] == 0) and visited[nx][ny] == 0:
                visited[nx][ny] = 1
                q.append((nx, ny))
                size += 1
                if a[nx][ny] == 0:
                    cnt += 1
    
    for i in range(n):
        for j in range(n):
            if a[i][j] == 0:
                visited[i][j] = 0
    
    return size, cnt 

def erase(start_x, start_y, main_b):
    visited[start_x][start_y] = -1
    a[start_x][start_y] = -2
    q = deque([(start_x, start_y)])
    
    while q:
        x, y = q.popleft()
        for d in range(4):
            nx, ny = x + dx[d], y + dy[d]
            if 0 <= nx < n and 0 <= ny < n and (a[nx][ny] == main_b or a[nx][ny] == 0) and visited[nx][ny] != -1:
                visited[nx][ny] = -1
                a[nx][ny] = -2
                q.append((nx, ny))

def gravity():
    for j in range(n):
        bb_index = [-1] # 가짜 바운더리 (공간 분리용)
        for i in range(n):
            if a[i][j] == -1:
                bb_index.append(i)
        bb_index.append(n) # 가짜 바운더리 (공간 분리용)
        
        for k in range(len(bb_index) - 1):
            tmp_box = []
            for l in range(bb_index[k + 1] - 1, bb_index[k], -1): # 구간 (bb_index[k] + 1 ~ bb_index[k + 1] - 1, 아래부터 채워야함)
                if a[l][j] != -2:
                    tmp_box.append(a[l][j])

            for l in range(bb_index[k + 1] - 1, bb_index[k], -1):
                if len(tmp_box) == 0:
                    a[l][j] = -2
                else:
                    a[l][j] = tmp_box.pop(0)

while True:
    max_size, max_cnt = 0, 0
    main_b, main_i, main_j = -1, -1, -1
    visited = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if a[i][j] > 0 and visited[i][j] == 0:
                b = a[i][j] # 기준 블럭 크기(일반)
                size, cnt = grouping(i, j, b) # 기준 블럭을 가지고 블럭 그룹 찾기
                #print(main_b, size, cnt)
                if size >= 2:  
                    if max_size < size: # 1
                        max_size = size
                        max_cnt = cnt
                        main_b, main_i, main_j = b, i, j
                    elif max_size == size:
                        if max_cnt <= cnt:
                            max_cnt = cnt
                            main_b, main_i, main_j = b, i, j 
                #print(main_b, size, cnt, main_i, main_j)

    erase(main_i, main_j, main_b) # 2
    result += max_size * max_size

    gravity() # 3

    #print(a)
    cpy_a = [row[:] for row in a]
    for i in range(n): # 4
        for j in range(n - 1, -1, -1):
            a[n - j - 1][i] = cpy_a[i][j]
    #print(a)

    gravity() # 5

    if max_size == 0:
        break
#a[0][0] -> a[n - 1][0]
#a[1][0] -> a[n - 1][1]
#a[2][0] -> a[n - 1][2]
#a[0][n - 1] -> a[0][0]
#a[0][n - 2] -> a[1][0]
#a[0][n - 3] -> a[2][0]



print(result)
#print(a)
#print(visited)
    # 블럭 그룹 크기 (size)
    # 무지개 cnt return

#print(n, m)
#print(a)
#print(visited)