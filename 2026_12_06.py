# https://acmicpc.net/problem/1021

n,m=map(int,input().split())
queue = list(range(1,n+1))
l=list(map(int,input().split()))
i=0
move=0
for t in l:
    a,b = i,i
    while queue[i]!=t:
        move+=1
        a+=1
        if a>=n: a-=n

        b-=1
        if b<0: b+=n

        if queue[a]==t: i=a
        elif queue[b]==t: i=b
    del queue[i]
    n=len(queue)
    if i>=n:i-=n
print(move)
