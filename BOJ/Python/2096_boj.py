import sys
input = lambda: sys.stdin.readline().rstrip()

n = int(input())
max_dp, min_dp = [[0] * 3 for _ in range(2)], [[0] * 3 for _ in range(2)] 

# dp[i % 2][j] = [i - 1][j]까지 도착했을 때 얻을 수 있는 최소 or 최대 점수
# dp[i % 2][0] = dp[(i - 1) % 2][0] or dp[(i - 1) % 2][1] + a
# dp[i % 2][1] = dp[(i - 1) % 2][0] or dp[(i - 1) % 2][1] or dp[(i - 1) % 2][2] + b
# dp[i % 2][2] = dp[(i - 1) % 2][1] or dp[(i - 1) % 2][2] + c
for i in range(n):
    a, b, c = map(int, input().split())
    
    max_dp[(i + 1) % 2][0] = max(max_dp[i % 2][0], max_dp[i % 2][1]) + a
    max_dp[(i + 1) % 2][1] = max(max_dp[i % 2][0], max_dp[i % 2][1], max_dp[i % 2][2]) + b
    max_dp[(i + 1) % 2][2] = max(max_dp[i % 2][1], max_dp[i % 2][2]) + c
    
    min_dp[(i + 1) % 2][0] = min(min_dp[i % 2][0], min_dp[i % 2][1]) + a
    min_dp[(i + 1) % 2][1] = min(min_dp[i % 2][0], min_dp[i % 2][1], min_dp[i % 2][2]) + b
    min_dp[(i + 1) % 2][2] = min(min_dp[i % 2][1], min_dp[i % 2][2]) + c
    #print(a,b,c)    

print(max(max_dp[n % 2]), min(min_dp[n % 2]))

'''
a = [list(map(int, input().split())) for _ in range(n)]

max_dp, min_dp = [[0] * 3 for _ in range(n + 1)], [[0] * 3 for _ in range(n + 1)]

# dp[i][j] = [i - 1][j]까지 도착했을 때 얻을 수 있는 최소 or 최대 점수
# dp[i][0] = dp[i - 1][0] or dp[i - 1][1] + a[i - 1][0]
# dp[i][1] = dp[i - 1][0] or dp[i - 1][1] or dp[i - 1][2] + a[i - 1][1]
# dp[i][2] = dp[i - 1][1] or dp[i - 1][2] + a[i - 1][2]
for i in range(1, n + 1):
    max_dp[i][0] = max(max_dp[i - 1][0], max_dp[i - 1][1]) + a[i - 1][0] 
    max_dp[i][1] = max(max_dp[i - 1][0], max_dp[i - 1][1], max_dp[i - 1][2]) + a[i - 1][1] 
    max_dp[i][2] = max(max_dp[i - 1][1], max_dp[i - 1][2]) + a[i - 1][2] 

    min_dp[i][0] = min(min_dp[i - 1][0], min_dp[i - 1][1]) + a[i - 1][0] 
    min_dp[i][1] = min(min_dp[i - 1][0], min_dp[i - 1][1], min_dp[i - 1][2]) + a[i - 1][1] 
    min_dp[i][2] = min(min_dp[i - 1][1], min_dp[i - 1][2]) + a[i - 1][2] 

#print(n)
#print(a)
print(max(max_dp[n]), min(min_dp[n]))
'''