import sys
input = lambda: sys.stdin.readline().rstrip()

a = [list(map(int, input())) for _ in range(4)]
k = int(input())
clocks = [0 for _ in range(4)]
result = 0

def rotate(wheel_num, clock):
    if clock == -1:
        save = a[wheel_num - 1][0]
        for j in range(7):
            a[wheel_num - 1][j] = a[wheel_num - 1][j + 1]
        a[wheel_num - 1][7] = save
    elif clock == 1:
        save = a[wheel_num - 1][7]
        for j in range(7, 0, -1):
            a[wheel_num - 1][j] = a[wheel_num - 1][j - 1]
        a[wheel_num - 1][0] = save

#print(a)
for i in range(k):
    wheel_num, clocks[wheel_num - 1] = map(int, input().split())
    #print(wheel_num, clock)
    
    for j in range(wheel_num - 1, 0, -1):
        if a[j][6] != a[j - 1][2]:
            if clocks[j] == -1:
                clocks[j - 1] = 1
            elif clocks[j] == 1:
                clocks[j - 1] = -1
    for j in range(wheel_num - 1, 3):
        if a[j][2] != a[j + 1][6]:
            if clocks[j] == -1:
                clocks[j + 1] = 1
            elif clocks[j] == 1:
                clocks[j + 1] = -1

    for j in range(1, 5):
        rotate(j, clocks[j - 1])
        clocks[j - 1] = 0
    #print(a)

for i in range(4):
    result += a[i][0] * pow(2, i)

print(result)

     
#print(a)
#print(k)
