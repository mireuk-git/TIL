# https://acmicpc.net/problem/1010

t = int(input())
for _ in range(t):
    n,m = map(int,input().split())
    # n==1일때 예외처리
    if n==1:
        print(m)
        continue
    # 초기화
    l = [0]*m
    for i in range(m-2,n-3,-1):
        l[i] = m-1-i
    # 단계 역순으로 진행(아래 점부터 연결할 수 있는 점의 가지수 계산)
    for i in range(1,n-1):
        before = l.copy()
        for j in range(m-2,n-i-3,-1):
            l[j]=before[j+1]+l[j+1]
    print(sum(l))