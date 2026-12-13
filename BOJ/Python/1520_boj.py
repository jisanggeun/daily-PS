import sys
input = lambda: sys.stdin.readline().rstrip()

m, n = map(int, input().split())
a = [list(map(int, input().split())) for _ in range(m)]
dp = [[0] * n for _ in range(m)]

dx = [-1, 1, 0, 0]
dy = [0, 0, -1, 1]

# dp[i][j] = i, j까지 가는 이동 경로의 경우의 수
# dp[i][j] = dp[(i-1)][(j)] * 아래가 가능한가 + dp[(i)][(j - 1)] * 오른쪽이 가능한가 + dp[i + 1][j] * 위가 가능한가 + dp[i][j + 1] * 왼쪽이 가능한가
dp[0][0] = 1

#높은 곳에서 낮은 곳으로 내려가는 문제이므로, 높이가 높은 칸부터 돌면 더 높은 상하좌우 칸도 먼저 계산되므로 0인채로 더해지는 문제 해결
heights_cells = []

for i in range(m):
    for j in range(n):
        heights_cells.append((a[i][j], i, j))

heights_cells.sort(reverse=True) # 높은 순으로 정렬

# dp 
for h, i, j in heights_cells:
    for d in range(4):
        nx, ny = i + dx[d], j + dy[d]
        if 0 <= nx < m and 0 <= ny < n:
            if h < a[nx][ny]:
                dp[i][j] += dp[nx][ny]

#print(m, n)
#print(a)
print(dp[m - 1][n - 1])