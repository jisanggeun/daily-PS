import sys
input = lambda: sys.stdin.readline().rstrip()

n = int(input())
table = [[0] * n for _ in range(n)]

arr = [list(map(int, input().split())) for _ in range(n*n)]
dx = [-1, 1, 0, 0]
dy = [0, 0, -1, 1]

point = 0

for i in range(len(arr)):
    before_count, before_empty = -1, -1
    for j in range(n):
        for k in range(n):
            count, empty = 0, 0
            if table[j][k] == 0:
                for d in range(4):
                    nx, ny = j + dx[d], k + dy[d]
                    if 0 <= nx < n and 0 <= ny < n:
                        if table[nx][ny] == 0:
                            empty += 1
                        for fav in range(4):
                            if table[nx][ny] == arr[i][fav + 1]: 
                                count += 1
                if before_count < count or (before_count == count and before_empty < empty):
                    before_count, before_empty = count, empty
                    save_x, save_y = j, k
    table[save_x][save_y] = arr[i][0]

for j in range(n):
    for k in range(n):
        for i in range(len(arr)):
            count = 0
            if table[j][k] == arr[i][0]:
                for d in range(4):
                    nx, ny = j + dx[d], k + dy[d]
                    if 0 <= nx < n and 0 <= ny < n:
                        for fav in range(4):
                            if table[nx][ny] == arr[i][fav + 1]:
                                count += 1
            if count == 0:
                point += 0
            elif count == 1:
                point += 1
            elif count == 2:
                point += 10
            elif count == 3:
                point += 100
            else:
                point += 1000

print(point)