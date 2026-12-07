import sys
input = lambda: sys.stdin.readline().rstrip()

n, k = map(int, input().split())
#a = list(map(int, input().split()))
a = [[v, 0] for v in map(int, input().split())]
#print(a)
result = 1

while True:
    # 1
    save = a[2 * n - 1]
    for i in range(2 * n - 1, 0, -1):
        a[i] = a[i - 1]
    a[0] = save
    # 언제든지 로봇이 내리는 위치에 도달하면 그 즉시 내리는 조건
    if a[n - 1][1] == 1:
        a[n - 1][1] = 0
    # 2
    for i in range(n - 2, -1, -1):
        if a[i][1] == 1 and a[i + 1][1] == 0 and a[i + 1][0] >= 1: # 현재 위치에 로봇이 있고, 앞에 없어야 함
            a[i + 1][1], a[i][1] = a[i][1], 0
            a[i + 1][0] -= 1
            if a[n - 1][1] == 1: # 언제든지 로봇이 내리는 위치에 도달하면 그 즉시 내리는 조건
                a[n - 1][1] = 0
    # 3
    if a[0][0] != 0:
        a[0][1] = 1
        a[0][0] -= 1
    # 4
    cnt = 0
    for i in range(2 * n):
        if a[i][0] == 0:
            cnt += 1
    if cnt >= k:
        break 
    result += 1

#print(n, k)
print(result)