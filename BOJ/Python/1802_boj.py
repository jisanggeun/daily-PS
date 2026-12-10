import sys
input = lambda: sys.stdin.readline().rstrip()

import math
t = int(input())

#print(t)
def calculate():
    not_fold = 0
    pow_list = []

    l = int(math.log2(len(paper) + 1))
    #print(l)
    for i in range(l):
        pow_list.append(pow(2, i + 1) - 1)

    #print(pow_list)

    for i in pow_list:
        for j in range(i): # 작은 덩어리부터 비교하게 구현
            #print(j, i - j - 1, paper[j], paper[i - j - 1])
            if j == i - j - 1: # 덩어리 크기가 1이나, 중간끼리 비교하지마라고 넣은 조건문
                continue
            elif (paper[j] == '1' and paper[i - j - 1] == '1') or (paper[j] == '0' and paper[i - j - 1] == '0'): # 앞과 대응되는 뒤의 수가 같은 수가 나오면 안됨.
                not_fold = 1
                break
        #print(not_fold)
        if not_fold == 1:
            break
    
    if not_fold == 0:
        print("YES")
    else:
        print("NO")
        
for time in range(t):
    paper = str(input())
    calculate()
#print(pow_list)