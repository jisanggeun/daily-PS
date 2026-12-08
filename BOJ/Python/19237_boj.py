import sys
input = lambda: sys.stdin.readline().rstrip()

# 여기부터 코드
n, m, k = list(map(int, input().split()))
a = [list(map(int, input().split())) for _ in range(n)]
direct = list(map(int, input().split()))
priority = [[list(map(int, input().split())) for _ in range(4)] for i in range(m)]

dx = [-1, 1, 0, 0]
dy = [0, 0, -1, 1]

map_info = [[0] * n for _ in range(n)]

# 냄새 뿌림 (초기)
for i in range(n):
    for j in range(n):
        if a[i][j] != 0:
            map_info[i][j] = [a[i][j], k]

#print(direct)
time = 0

while True:
    cpy_a = [row[:] for row in a] 

    # 이동
    for i in range(n):
        for j in range(n):
            if a[i][j] != 0:
                num = a[i][j] - 1
                #print(a[i][j], direct[num]) 
                #print(priority[num][direct[num] - 1])
                shark_prior = priority[num][direct[num] - 1] # 4 3 1 2
                cnt = 0
                for d in shark_prior:
                    #print(d)
                    nx, ny = i + dx[d - 1], j + dy[d - 1]
                    if 0 <= nx < n and 0 <= ny < n and map_info[nx][ny] == 0:
                        if cpy_a[nx][ny] == 0: # 아무도 없을 때
                            cpy_a[nx][ny] = a[i][j]
                            cpy_a[i][j] = 0
                        else: # 자리를 누가 선점했을 때
                            if cpy_a[nx][ny] > a[i][j]: # 작은 애가 큰 애 먹음
                                cpy_a[nx][ny] = a[i][j]
                                cpy_a[i][j] = 0
                            else:
                                cpy_a[i][j] = 0
                                
                        #print(map_info[i][j])
                        direct[num] = d 
                        break
                    else:
                        cnt += 1
                        if cnt == 4:
                            for d2 in shark_prior: # 갈 곳 없을 때 자기 냄새로 돌아가는데, 우선순위 걸림
                                nx2, ny2 = i + dx[d2 - 1], j + dy[d2 - 1]
                                if 0 <= nx2 < n and 0 <= ny2 < n and map_info[nx2][ny2][0] == num + 1: 
                                    cpy_a[nx2][ny2] = a[i][j]
                                    cpy_a[i][j] = 0
                                    direct[num] = d2
                                    break
                            break
    #print(cpy_a)
    a = cpy_a
    #print(a)
    
    # 전체 냄새 - 1
    for i in range(n):
        for j in range(n):
            if map_info[i][j] != 0:
                map_info[i][j][1] -= 1
                if map_info[i][j][1] == 0:
                    map_info[i][j] = 0
                
    # 새 냄새 뿌리기
    shark_num = 0 
    for i in range(n):
        for j in range(n):
            if a[i][j] != 0:
                map_info[i][j] = [a[i][j], k]
                shark_num += 1
                   
    time += 1

    if time > 1000: # 1001번째에 상어가 1마리 남아도 -1 출력해야 하므로 위로 배치
        print(-1)
        break 

    if shark_num == 1:
        print(time)
        break

#print(map_info)

#print(n, m, k)
#print(a)
#print(priority)