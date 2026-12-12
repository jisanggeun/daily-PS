import sys
input = lambda: sys.stdin.readline().rstrip()

n = int(input())
dp = [0 for _ in range(2 * n + 1)]

# dp[i] == 3*i 크기 벽을 2*1, 1*2 크기 타일로 채우는 경우의 수
# dp[2i] = 3*dp[2(i - 1)] + 2*dp[2(i - 2)] + .... + 2*dp[0]
dp[0] = 1 # 채울 칸이 0칸이므로, 다 채운 상태 = 경우의 수 1 
dp[1] = 0 # 채울 칸이 3칸인데, 2*1, 1*2 타일로는 채울 수 없음 = 경우의 수 0

if n >= 2:
    dp[2] = 3
    for i in range(2, n // 2 + 1):
        dp[2 * i] = 3 * dp[2 * (i - 1)] 
        for j in range(2, i + 1):
            dp[2 * i] += 2 * dp[2 * (i - j)] 

print(dp[n])

# 3*2 = 3
# 3*4 = 3*(3)+2
# 3*6 = 3(3*3+2)+2*3+2
# 3*8 = 3(3(3*3+2)+2*3+2)+2*(3*3+2)+2*3+2

# dp[2] = 3 * dp[0]
# dp[4] = 3*dp[2] + 2*dp[0]
# dp[6] = 3*dp[4] + 2*dp[2] + 2*dp[0]
# dp[8] = 3*dp[6] + 2*dp[4] + 2*dp[2] + 2*dp[0]
# ==> dp[2i] = 3*dp[2(i - 1)] + 2*dp[2(i - 2)] + .... + 2*dp[0]

#print(n)
#print(dp)