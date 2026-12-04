import sys
input = lambda: sys.stdin.readline().rstrip()

# 여기부터 코드
r, c, t = map(int, input().split())
a = [list(map(int, input().split())) for _ in range(r)]

dx = [-1, 1, 0, 0]
dy = [0, 0, -1, 1]

for cycle in range(t):
    map_a = [[0] * c for _ in range(r)]
    # 미세먼지 확산
    for i in range(r):
        for j in range(c):
            if a[i][j] == -1:
                continue

            cnt = 0
            for d in range(4):
                nx, ny = i + dx[d], j + dy[d]

                if 0 <= nx < r and 0 <= ny < c and a[nx][ny] != -1:
                    cnt += 1
                    #print(a[i][j] // 5)
                    map_a[nx][ny] += a[i][j] // 5

            map_a[i][j] += a[i][j] - ((a[i][j] // 5) * cnt) 
            
    # 공기 청정기
    down_flag = 0
    for i in range(r):
        for j in range(c):
            if a[i][j] == -1 and down_flag == 0 : # up
                down_flag = 1
                for left in range(i - 1, -1, -1):
                    map_a[left + 1][0] = map_a[left][0]
                for up in range(c - 1):
                    map_a[0][up] = map_a[0][up + 1]
                for right in range(i):
                    map_a[right][c - 1] = map_a[right + 1][c - 1]
                map_a[i][j] = 0 # 청소기에서 갓 나온 바람은 깨끗한 바람임     
                for bot in range(c - 1, 0, -1):
                    map_a[i][bot] = map_a[i][bot - 1]

            elif a[i][j] == -1: # down
                for left in range(i, r - 1):
                    map_a[left][0] = map_a[left + 1][0]
                for down in range(c - 1):
                    map_a[r - 1][down] = map_a[r - 1][down + 1]
                for right in range(r - 1, i, -1):
                    map_a[right][c - 1] = map_a[right - 1][c - 1]
                map_a[i][j] = 0 # 청소기에서 갓 나온 바람은 깨끗한 바람임 
                for up in range(c - 1, 0, -1):
                    map_a[i][up] = map_a[i][up - 1]
            
    for i in range(r):
        for j in range(c):  
            if a[i][j] == -1:      
                map_a[i][j] = -1
    
    #print(map_a)

    a = map_a

score = 0

for i in range(r):
    for j in range(c):
        score += a[i][j]

print(score + 2)


#print(map_a)
#print(r, c, t)
#print(a)