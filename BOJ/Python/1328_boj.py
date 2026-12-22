import sys
input = lambda: sys.stdin.readline().rstrip()

n, l, r = map(int, input().split())

'''
1 1 1
2 2 1 | 2 1 2
3 3 1 | 3 2 2 | 3 1 3 | 3 2 1 | 3 1 2 
'''

# dp[k][i][j] == 총 빌딩 개수는 k개고, 왼쪽에서 i개, 오른쪽에서 j개 가능한 빌딩 순서의 경우의 수
# dp[k][i][j] = dp[k - 1][i - 1][j] + dp[k - 1][i][j - 1] + dp[k - 1][i][j] * (k - 2) // 왼쪽 + 오른쪽 + 사이
dp = [[[0] * (r + 1) for _ in range(l + 1)] for __ in range(n + 1)]

dp[1][1][1] = 1

for k in range(2, n + 1):
    for i in range(1, l + 1):
        for j in range(1, r + 1):
            dp[k][i][j] = dp[k - 1][i - 1][j] + dp[k - 1][i][j - 1] + dp[k - 1][i][j] * (k - 2)

#print(n, l, r)
print(dp[n][l][r] % 1000000007)