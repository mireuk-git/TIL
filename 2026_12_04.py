# https://acmicpc.net/problem/1011

t = int(input())
for _ in range(t):
    x,y = map(int,input().split())
    d = y-x
    k=1
    c=1
    while k**2<d:
        if d<=k**2+k:
            c=2*k
            break
        else:
            k+=1
            c=2*k-1
    print(c)
    
