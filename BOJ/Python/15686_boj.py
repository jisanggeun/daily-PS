import sys
input = lambda: sys.stdin.readline().rstrip()

from itertools import combinations

n, m = map(int, input().split())
map_info = [list(map(int, input().split())) for _ in range(n)]
house = []
chicken = []

for i in range(n):
    for j in range(n):
        if map_info[i][j] == 1:
            house.append((i + 1, j + 1))
        elif map_info[i][j] == 2:
            chicken.append((i + 1, j + 1))

chicken_loc = list(combinations(chicken, m))

result = 9999

for i in range(len(chicken_loc)):
    min_distance = 0
    for j in range(len(house)):
        distance = 9999
        for k in range(len(chicken_loc[i])):
            distance = min(distance, abs(house[j][0] - chicken_loc[i][k][0]) + abs(house[j][1] - chicken_loc[i][k][1]))
        min_distance += distance
    result = min(min_distance, result)
print(result)