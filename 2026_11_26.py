# https://acmicpc.net/problem/6186

r,c = map(int,input().split())
mat = []
for _ in range(r):
    mat.append(input())

visited = [[False if mat[i][j]=='#' else True for j in range(c)] for i in range(r)]
vector = [(1,0),(-1,0),(0,1),(0,-1)]
count = 0
for i in range(r):
    for j in range(c):
        if not visited[i][j]:
            visited[i][j]=True
            for x,y in vector:
                if 0<=i+x<r and 0<=j+y<c:
                    visited[i+x][j+y]=True
            count+=1
print(count)

