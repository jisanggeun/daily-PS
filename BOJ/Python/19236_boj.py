import sys
input = lambda: sys.stdin.readline().rstrip()

info = [list(map(int, input().split())) for _ in range(4)]

fish = []
direct = []

cost = 0
result = 0

dx = [-1, -1, 0, 1, 1, 1, 0, -1]
dy = [0, -1, -1, -1, 0, 1, 1, 1]

for k in range(len(info)):
    fish.append(info[k][0::2])
    direct.append(info[k][1::2])         

cost += fish[0][0]
fish[0][0] = -1

def move_fish(fish, direct): 
    for i in range(1, 17):
        found = False
        for j in range(4):
            for k in range(4):
                if fish[j][k] == i:
                    nx, ny = j + dx[direct[j][k] - 1], k + dy[direct[j][k] - 1]
                    if 0 <= nx < 4 and 0 <= ny < 4 and fish[nx][ny] != -1:
                        # 물고기 and 방향 교체
                        found = True
                        fish[j][k], fish[nx][ny] = fish[nx][ny], fish[j][k]
                        direct[j][k], direct[nx][ny] = direct[nx][ny], direct[j][k]
                    else:
                        # 방향 전환
                        cur = direct[j][k] - 1
                        for turn in range(8):
                            d = (cur + turn) % 8 
                            nx, ny = j + dx[d], k + dy[d]
                            
                            if 0 <= nx < 4 and 0 <= ny < 4 and fish[nx][ny] != -1:
                                direct[j][k] = d + 1
                                found = True

                                fish[j][k], fish[nx][ny] = fish[nx][ny], fish[j][k]
                                direct[j][k], direct[nx][ny] = direct[nx][ny], direct[j][k]
                                break
                if found:
                    break
            if found:
                break

def dfs(fish, direct, start_x, start_y, total):
    global result
    move_fish(fish, direct)
    
    d = direct[start_x][start_y] - 1
    candidates = []
    for step in range(1, 4):
        nx, ny = start_x + dx[d] * step, start_y + dy[d] * step
        if not (0 <= nx < 4 and 0 <= ny < 4):
            break
        if fish[nx][ny] > 0:
            candidates.append((nx, ny))

    if len(candidates) == 0:
        result = max(total, result)
        return
    else:
        for nx, ny in candidates:
            new_fish = [row[:] for row in fish]
            new_direct = [row[:] for row in direct]
        
            eat = new_fish[nx][ny]
            new_fish[start_x][start_y] = 0
            new_fish[nx][ny] = -1

            dfs(new_fish, new_direct, nx, ny, total + eat)

dfs(fish, direct, 0, 0, cost)
print(result)
