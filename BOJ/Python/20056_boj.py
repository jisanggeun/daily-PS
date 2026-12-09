import sys
input = lambda: sys.stdin.readline().rstrip()

n, m, k = list(map(int, input().split()))
a = [list(map(int, input().split())) for _ in range(m)]

table = [[[0, 0, 0, 0, 0, 0] for _ in range(n)] for _ in range(n)] 

dx = [-1, -1, 0, 1, 1, 1, 0, -1]
dy = [0, 1, 1, 1, 0, -1, -1, -1]

#print(a)
            
for t in range(k):
    # 이동
    for f in range(len(a)):
        r, c, m_i, s, d = a[f]
        #print(r,c,m_i,s,d)
        #a[r - 1][c - 1] -> d 방향으로 s번 이동 

        nr, nc = (r + dx[d] * s - 1) % n, (c + dy[d] * s - 1) % n 
        # print(nr, nc)
        table[nr][nc][0] += m_i # 질량 합
        table[nr][nc][1] += s # 속력 합
        table[nr][nc][2] += 1  # 개수
        
        if d % 2 == 1:
            table[nr][nc][3] += 1 # 홀수
            table[nr][nc][5] = d # 1개만 들어갈 걸 대비해 만든 칸
        else: 
            table[nr][nc][4] += 1 # 짝수
            table[nr][nc][5] = d # 1개만 들어갈 걸 대비해 만든 칸
        
    a = []

    for i in range(n):
        for j in range(n):
            if table[i][j][2] >= 2: # 이동 모두 끝나고, 2개 이상 파이어볼 찾기
                m_i, s = table[i][j][0] // 5, table[i][j][1] // table[i][j][2]
                if table[i][j][3] == 0 or table[i][j][4] == 0:
                    d_list = [0, 2, 4, 6] # 0 2 4 6
                else:
                    d_list = [1, 3, 5, 7] # 1 3 5 7

                table[i][j] = [0, 0, 0, 0, 0, 0]

                if m_i > 0:
                    for d in d_list:
                        a.append([i + 1, j + 1, m_i, s, d])
            elif table[i][j][2] == 1: # 1개 일 경우 이어서 저장
                a.append([i + 1, j + 1, table[i][j][0], table[i][j][1], table[i][j][5]])
                table[i][j] = [0, 0, 0, 0, 0, 0]
                
result = 0

for i in range(len(a)):
    if a[i][2] > 0:
        result += a[i][2]

print(result)