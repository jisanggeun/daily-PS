import sys
input = lambda: sys.stdin.readline().rstrip()

n, k = map(int, input().split())

# dp[k][i] = k개를 더해서 i가 되는 경우의 수 
# dp[k][i] += dp[k-1][i-l] * dp[1][l]

dp = [[0] * (n + 1) for _ in range(k + 1)] # dp 생성
#print(dp)
dp[0][0] = 1 

for si in range(n + 1): # 1번 더해서 si가 바로 되는 경우의 수는 무조건 1임
    dp[1][si] = 1

#print(dp[1][0])

for j in range(2, k + 1):
    for i in range(n + 1):
        for l in range(i + 1):
            dp[j][i] += dp[j - 1][i - l] * dp[1][l]
            #print(dp[1][0])
print(dp[k][n] % 1000000000)