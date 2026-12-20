import sys
input = lambda: sys.stdin.readline().rstrip()

t = int(input())
n = int(input())
a = list(map(int, input().split()))
m = int(input())
b = list(map(int, input().split()))

#print(t)
#print(n, m)
#print(a, b)

a_dict, b_dict = {}, {}

for i in range(n): # a 부분합 개수 저장
    total = a[i]
    if a[i] in a_dict:
        a_dict[a[i]] += 1
    else:
        a_dict[a[i]] = 1
    for j in range(i + 1, n):
        total += a[j]
        if total in a_dict:
            a_dict[total] += 1
        else:
            a_dict[total] = 1
    
for i in range(m): # b 부분합 개수 저장
    total = b[i]
    if b[i] in b_dict:
        b_dict[b[i]] += 1
    else:
        b_dict[b[i]] = 1
    for j in range(i + 1, m):
        total += b[j]
        if total in b_dict:
            b_dict[total] += 1
        else:
            b_dict[total] = 1
        
    #if a[_] in a_dict:
    #    a_dict[a[_]] += 1
    #else:
    #    a_dict[a[_]] = 1

#print(a_dict)
#print(b_dict)
result = 0

for i in a_dict: # 두 부분합 개수 계산
    if t - i in b_dict:
        #print(t - i)
        result += a_dict[i] * b_dict[t - i]

print(result)