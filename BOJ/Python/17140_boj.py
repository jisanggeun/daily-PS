import sys
input = lambda: sys.stdin.readline().rstrip()

from collections import Counter

# 여기부터 코드
r, c, k = map(int, input().split())
a = [list(map(int, input().split())) for _ in range(3)]

count = 0

while True:
    new_a = []
    
    if r - 1 < len(a) and c - 1 < len(a[0]) and a[r - 1][c - 1] == k: 
        print(count)
        break
    
    elif count == 100:
        print(-1)
        break

    if len(a) >= len(a[0]): # 행 >= 열
        for row in a:
            new_row = []
            pairs = list(Counter(x for x in row if x != 0).items())
            pairs = sorted(pairs, key=lambda x: (x[1], x[0]))
            #print(pairs)
            for num, cnt in pairs:
                new_row += [num, cnt]
        
            new_a.append(new_row[:100])

        max_len = max(len(row) for row in new_a)
        #print(max_len)
        for row in new_a:
            row += [0] * (max_len - len(row))

        #print(new_a)
        a = new_a
        #break
        count += 1
    else:
        for col in range(len(a[0])):
            new_col = []
            column = [a[i][col] for i in range(len(a))]

            pairs = list(Counter(x for x in column if x != 0).items())
            pairs = sorted(pairs, key=lambda x: (x[1], x[0]))
            
            for num, cnt in pairs:
                new_col += [num, cnt]
            
            new_a.append(new_col[:100])

        max_len = max(len(col) for col in new_a)
        for col in new_a:
            col += [0] * (max_len - len(col))
        #print(max_len)

        #print(new_a)

        # 행 열 변경
        a = [[new_a[j][i] for j in range(len(new_a))] for i in range(max_len)]
        count += 1
        #print(a) 

# print(r, c, k)
# print(a)

#print(pairs)
