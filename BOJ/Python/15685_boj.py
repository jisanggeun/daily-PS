import sys
input = lambda: sys.stdin.readline().rstrip()

n = int(input())
d_curve = [list(map(int, input().split())) for _ in range(n)]
map_info = [[0] * 101 for _ in range(101)]
order = []

for i in range(n):
    x, y, d, g = d_curve[i]
    #print(x, y, d, g)

    map_info[x][y] = 1
    cur_x, cur_y = x, y
    order.append(d)
    if d == 0:
        cur_x += 1
    elif d == 1:
        cur_y -= 1
    elif d == 2:
        cur_x -= 1
    elif d == 3:
        cur_y += 1
    map_info[cur_x][cur_y] = 1

    for j in range(g):
        # order 거꾸로 뒤집고, +1 %4 (90도 회전한 걸 표현하기 위함) 
        reverse_order = order[::-1]
        for k in range(len(reverse_order)):
            reverse_order[k] += 1
            reverse_order[k] = reverse_order[k] % 4
        
        # order에 맞게 이동
        for k in range(len(reverse_order)):
            #print(k)
            if reverse_order[k] == 0:
                cur_x += 1
            elif reverse_order[k] == 1:
                cur_y -= 1
            elif reverse_order[k] == 2:
                cur_x -= 1
            elif reverse_order[k] == 3:
                cur_y += 1
            map_info[cur_x][cur_y] = 1
        
        # order 뒤에 이음
        order.extend(reverse_order)

    order = []

dx = [1, 0, 1]
dy = [0, 1, 1]
result = 0        

for i in range(100):
    for j in range(100):
        if map_info[i][j] == 1:
            not_curve = 0
            for d in range(3):
                nx, ny = i + dx[d], j + dy[d]
                if map_info[nx][ny] == 0:
                    not_curve = 1
                    break
            if not_curve == 0:
                result += 1

#print(d_curve)
#print(map_info)
print(result)