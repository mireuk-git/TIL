# https://acmicpc.net/problem/1012

import sys
input = sys.stdin.readline

t = int(input().strip())
for _ in range(t):
    m,n,k = map(int,input().split())
    visited = [[True]*m for _ in range(n)]
    for _ in range(k):
        j,i = map(int,input().split())
        visited[i][j] = False

    vector = [(1,0),(-1,0),(0,1),(0,-1)]
    count = 0
    # dfs
    queue = []
    for i in range(n):
        for j in range(m):
            if visited[i][j]==False: 
                queue.append((i,j))
                count+=1
            while queue:
                y,x = queue.pop()
                visited[y][x]=True
                for v1,v2 in vector:
                    if 0<=y+v1<n and 0<=x+v2<m and not visited[y+v1][x+v2]:
                        queue.append((y+v1,x+v2))
    print(count)
