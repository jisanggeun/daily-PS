import sys
input = lambda: sys.stdin.readline().rstrip()

n, c = map(int, input().split())
m = int(input())
box_info = [list(map(int, input().split())) for _ in range(m)]
deli_info = [[0, 0, 0] for _ in range(m)]
loaded_info = []
result = 0
start = 0
#print(n, c)
#print(m)
#print(box_info)

# 정렬
box_info.sort()

#print(box_info)
#print(deli_info)

for j in range(n): # 마을 방문
    for i in loaded_info[:]: # 하차
        if box_info[i][0] > j + 1:
            break    
        if box_info[i][0] < j + 1 and box_info[i][0] < j + 1:
            if deli_info[i][2] == 0:
                continue
        if box_info[i][1] == j + 1: 
            c += deli_info[i][2]
            result += deli_info[i][2]
            deli_info[i][2] = 0
            loaded_info.remove(i)

    while start < m and box_info[start][0] == j + 1: # 상차
        i = start
        start += 1
        if c >= box_info[i][2]:
            deli_info[i] = box_info[i]
            c -= box_info[i][2]
            loaded_info.append(i)
        elif c < box_info[i][2]:
            # 가까우면 남은 택배 버리고 갈아끼워야 하는거
            deli_info[i][0], deli_info[i][1] = box_info[i][0], box_info[i][1]
            deli_info[i][2] += c
            c -= c
            # if 도착 장소가 더 짧은 게 우선되게
            order = sorted([k for k in loaded_info if deli_info[k][2] != 0], key=lambda k: deli_info[k][1], reverse=True)
            for k in order:
                if deli_info[k][1] <= box_info[i][1]:
                    break
                elif deli_info[k][1] > box_info[i][1]:
                    c += deli_info[k][2]

                    #box_info[i][2]-deli_info[i][2] vs deli_info[k][2]
                    gap = min(box_info[i][2] - deli_info[i][2], deli_info[k][2])
                    deli_info[i][2] += gap
                    c -= gap
                    
                    deli_info[k][2] = c
                    if deli_info[k][2] == 0:
                        loaded_info.remove(k)
                    c -= c
            if deli_info[i][2] != 0:
                loaded_info.append(i)
print(result)