import sys
input = lambda: sys.stdin.readline().rstrip()

encrypt = str(input())

# dp[i] = length가 i인 암호를 앞에서 읽었을 때 나올 수 있는 해석의 경우의 수
#dp[i] = dp[i - 1] * 마지막 자리 숫자가 0이 아니면 1, 0이면 0 + dp[i - 2] * 마지막에서 2자리 숫자가 10 ~ 26이면 1 아니면 0
dp = [0] * 5001
dp[0] = 1 # dp[0] = 아무것도 안읽은 암호(length = 0)의 경우의 수는 항상 1

for i in range(1, len(encrypt) + 1):
    if i == 1:
        if encrypt[i - 1] != '0':
            dp[i] = dp[i - 1] * 1
        else:
            dp[i] = 0
    else: 
        if encrypt[i - 1] != '0':
            if int(encrypt[i - 2 : i]) >= 10 and int(encrypt[i - 2 : i]) <= 26:
                dp[i] = dp[i - 1] * 1 + dp[i - 2] * 1
            else:
                dp[i] = dp[i - 1] * 1 + 0
        else:
            if int(encrypt[i - 2 : i]) >= 10 and int(encrypt[i - 2 : i]) <= 26:
                dp[i] = 0 + dp[i - 2] * 1
            else:
                dp[i] = 0

if sum(dp) == 0:
    print(0)
else:
    print(dp[len(encrypt)] % 1000000)

#print(encrypt)
#print(dp)