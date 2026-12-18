import sys
input = lambda: sys.stdin.readline().rstrip()

n = int(input())
w = [list(map(int, input().split())) for _ in range(n)]

INF = float('inf')
result = INF

# dp[i][visited] = 목적지가 i까지인 외판원의 순회에 필요한 최소 비용 / visited = 방문한 도시 2진수로 변환해 표시
# dp[i][visited] = min(dp[j][visited - 2**(i-1)] + w[j - 1][i - 1], ...)
dp = [[INF] * (2 ** n) for _ in range(n + 1)]  

dp[1][1] = 0

for v in range(2 ** n):
    if v & 2 ** (1 - 1) != 0: # 1번 도시 방문한 경우
        for i in range(1, n + 1):
            if v & 2 ** (i - 1) != 0: # i번 도시 방문한 경우
                for j in range(1, n + 1):
                    if w[i - 1][j - 1] == 0: # i -> j로 가는 길이 없는 경우 고려
                        continue
                    if v & 2 ** (j - 1) != 0: # j번 도시 방문한 경우
                        dp[j][v] = min(dp[i][v - 2 ** (j - 1)] + w[i - 1][j - 1], dp[j][v]) # 갱신

for i in range(1, n + 1):
    if dp[i][2 ** n - 1] != INF and w[i - 1][0] != 0: # i -> 1로 가는 길이 없는 경우 고려 
        result = min(dp[i][2 ** n - 1] + w[i - 1][0], result)

print(result)
#print(n)
#print(w)

'''
참고
1. 2 ** (j - 1) 보다 1 << (j - 1)이 더 빠름.
2. min도 >로 조건문 붙여서 하면 더 빠름.
'''