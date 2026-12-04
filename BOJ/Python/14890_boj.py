import sys
input = lambda: sys.stdin.readline().rstrip()

# 여기부터 코드
n, l = map(int, input().split())
map_info = [list(map(int, input().split())) for _ in range(n)]

#print(slope)
count = 0

# 가로 순회
for i in range(n):
    slope = [0 for _ in range(n)]
    impossible, start = 0, 0
    same = 1
    for j in range(1, n):
        if map_info[i][start] != map_info[i][j]:
            if map_info[i][start] == map_info[i][j] - 1:
                if same >= l:
                    for k in range(l):
                        if slope[start - k] != 0:
                            impossible = 1
                    if impossible == 1: 
                        break
                    for k in range(l):
                        slope[start - k] = 1
                    same = 1
                    start = j 
                else:
                    impossible = 1
                    break      
            elif map_info[i][start] == map_info[i][j] + 1:
                same = 1
                start = j 
                if start + l - 1 >= n:
                    impossible = 1
                    break
                for k in range(l):
                    if slope[start + k] != 0 or map_info[i][start + k] != map_info[i][start]:
                        impossible = 1
                if impossible == 1:
                    break
                for k in range(l):
                    slope[start + k] = 2
            else: 
                impossible = 1
                break
        else:
            start = j
            same += 1
    if impossible == 0:
        count += 1

# 세로 순회
for i in range(n):
    slope = [0 for _ in range(n)]
    impossible, start = 0, 0
    same = 1
    for j in range(1, n):
        if map_info[start][i] != map_info[j][i]:
            if map_info[start][i] == map_info[j][i] - 1:
                if same >= l:
                    for k in range(l):
                        if slope[start - k] != 0:
                            impossible = 1
                    if impossible == 1: 
                        break
                    for k in range(l):
                        slope[start - k] = 1
                    same = 1
                    start = j 
                else:
                    impossible = 1
                    break      
            elif map_info[start][i] == map_info[j][i] + 1:
                same = 1
                start = j 
                if start + l - 1 >= n:
                    impossible = 1
                    break
                for k in range(l):
                    if slope[start + k] != 0 or map_info[start + k][i] != map_info[start][i]:
                        impossible = 1
                if impossible == 1:
                    break
                for k in range(l):
                    slope[start + k] = 2
            else: 
                impossible = 1
                break
        else:
            start = j
            same += 1
    if impossible == 0:
        count += 1
        
print(count)
#print(n, l)
#print(map_info)