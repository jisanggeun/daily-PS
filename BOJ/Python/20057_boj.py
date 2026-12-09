import sys
input = lambda: sys.stdin.readline().rstrip()

n = int(input())
a = [list(map(int, input().split())) for _ in range(n)]

dx = [0, 1, 0, -1]
dy = [-1, 0, 1, 0]

d = 0
cnt = 0
times = 1
result = 0

sx, sy = (n - 1) // 2, (n - 1) // 2

def rotate(a):
    return [(-c, r, v) for r, c, v in a]

base = [(0, -2, 5), (-1, -1, 10), (1, -1, 10), (-1, 0, 7), (1, 0, 7), (-2, 0, 2), (2, 0, 2), (-1, 1, 1), (1, 1, 1)]
patterns = [base]

for i in range(3): # rotate 반시계 
    patterns.append(rotate(patterns[i]))

# 이동
while True:
    for i in range(times):
        nx, ny = sx + dx[d], sy + dy[d]
        sx, sy = nx, ny
        #print(sx, sy)
        # 모래 이동
        nx, ny = sx + dx[d], sy + dy[d]
        one, two, five, seven, ten = a[sx][sy] // 100, a[sx][sy] * 2 // 100, a[sx][sy] * 5 // 100, a[sx][sy] * 7 // 100, a[sx][sy] * 10 // 100
        alpha = a[sx][sy] - (one * 2 + two * 2 + five + seven * 2 + ten * 2)

        if 0 <= nx < n and 0 <= ny < n: # 격자 안
            a[nx][ny] += alpha
        else: # 격자 밖
            result += alpha

        cur = a[sx][sy]
        for dr, dc, v in patterns[d]:
            if 0 <= sx + dr < n and 0 <= sy + dc < n: # 격자 안
                a[sx + dr][sy + dc] += cur * v // 100
            else: # 격자 밖
                result += cur * v // 100
            
        if sx == 0 and sy == 0:
            break

    if sx == 0 and sy == 0:
        break
    d = (d + 1) % 4
    cnt += 1
    if cnt % 2 == 0:
        times += 1
        cnt = 0 

print(result)
#print(n)
#print(a)

"""print(sx, sy)
nx, ny = sx + dx[d], sy + dy[d]
sx, sy = nx, ny
d += 1
print(sx, sy)
nx, ny = sx + dx[d], sy + dy[d]
sx, sy = nx, ny
d += 1
print(sx, sy)
nx, ny = sx + dx[d], sy + dy[d]
sx, sy = nx, ny
print(sx, sy)
nx, ny = sx + dx[d], sy + dy[d]
sx, sy = nx, ny
d += 1
print(sx, sy)
nx, ny = sx + dx[d], sy + dy[d]
sx, sy = nx, ny
print(sx, sy)
nx, ny = sx + dx[d], sy + dy[d]
sx, sy = nx, ny
d += 1
print(sx, sy)"""