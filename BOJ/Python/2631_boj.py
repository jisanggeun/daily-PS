import sys
input = lambda: sys.stdin.readline().rstrip()

a = []

n = int(input())
for _ in range(n):
    a.append(int(input()))

# dp[i] = i명의 아이들이 임의 순서로 줄 서있을 때, 번호 순서대로 배치하기 위한 옮겨지는 아이의 최소 수
# dp[i] = i - l (l = 안 움직이는 놈, 올라가는 번호의 개수가 최대인 값)
l_list = [1] * n # l 후보들을 모아둔 list로, l_list[i]는 i번째 아이가 마지막인 번호가 커지는 줄의 최대 인원

#print(l_list)

for i in range(n):
    for j in range(i + 1, n):
        if a[i] < a[j]:
#            print(l_list, a[i], a[j])
            l_list[j] = max(l_list[j], l_list[i] + 1)
#            print(l_list)

print(n - max(l_list))
#print(a)