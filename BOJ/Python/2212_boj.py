import sys
input = lambda: sys.stdin.readline().rstrip()

n = int(input())
k = int(input())
a = list(map(int, input().split()))

# 정렬
a.sort()

delta_a = []

# 간격 구해서 list에 저장
for i in range(n - 1):
    delta_a.append(a[i + 1] - a[i]) 

#print(delta_a)

# 집중국 세우기 (간격이 가장 큰 놈)
for i in range(k - 1): # k - 1번 자르기
    if len(delta_a) > 0:
        idx = delta_a.index(max(delta_a))
        delta_a.pop(idx)
    else:
        idx = 0

result = sum(delta_a)
print(result)

#print(n, k)
#print(a)
#print(delta_a)