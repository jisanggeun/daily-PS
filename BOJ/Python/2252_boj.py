import sys
input = lambda: sys.stdin.readline().rstrip()

n, m = map(int, input().split())
stu_list = [[_ + 1, 0, []] for _ in range(n)]
cmp_list = [list(map(int, input().split())) for _ in range(m)]
l = []

idx = 0

for a, b in cmp_list: 
    stu_list[b - 1][1] += 1 # b보다 앞에 있으면 숫자 셈 (제일 앞에 있는지 찾으려고) 
    stu_list[a - 1][2].append(b) # a보다 뒤에 있는 놈들은 list에 넣음 (후에 이어 넣어야 하니까 index 기억용)

for stu_num, cost, _ in stu_list: 
    if cost == 0: # cost == 0이면, 얘가 제일 앞에 설 수 있다는 뜻
        l.append(stu_num) 

while idx < len(l):
    stu_num, stu_next = stu_list[l[idx] - 1][0], stu_list[l[idx] - 1][2] # l[idx]의 현재 숫자와 뒤에 있는 놈들을 가진 list 추출 
    
    for i in stu_next:
        stu_list[i - 1][1] -= 1 # cost 줄이기
        if stu_list[i - 1][1] == 0: # cost == 0, 차선 중 얘가 제일 앞에 설 수 있다는 뜻
            l.append(stu_list[i - 1][0])
    
    idx += 1
    #print(stu_num)

for i in l:
    print(i, end=" ")

#print(n, m)
#print(stu_list)
#print(cmp_list)
#print(l)