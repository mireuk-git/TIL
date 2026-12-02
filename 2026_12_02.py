# https://acmicpc.net/problem/1002

t=int(input())
for _ in range(t):
    x1,y1,r1,x2,y2,r2 = map(int,input().split())
    d = ((x1-x2)**2+(y1-y2)**2)**0.5

    if max(r1,r2,d)==d:
        if r1+r2<d: print(0) #두 원이 만나지 않음
        elif r1+r2==d: print(1) #겹치지 않는 원이 접함
        else: print(2) #두점에서 만남
    else:
        a = max(r1,r2)
        b = min(r1,r2)
        if a<b+d: print(2)
        elif d==0 and a==b: print(-1)
        elif a==b+d: print(1)
        else: print(0)
