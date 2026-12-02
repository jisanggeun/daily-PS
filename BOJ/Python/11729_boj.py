import sys
input = lambda: sys.stdin.readline().rstrip()

n = int(input())

def hanoi_top(n, start, mid, end):
    if n == 0:
        return 
    hanoi_top(n-1, start, end, mid)
    print(start, end)
    hanoi_top(n-1, mid, start, end)
    
print(pow(2,n) - 1)    
hanoi_top(n, 1, 2, 3)