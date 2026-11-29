# https://acmicpc.net/problem/1189

r,c,k = map(int,input().split())
mat = []
visited_p = [[False]*c for _ in range(r)]
for i in range(r):
    mat.append(input())
    for j in range(c):
        if mat[i][j] == 'T':
            visited_p[i][j] = True

# dfs
count=0
def dfs(x,y,l,visited_origin):
    visited = [i.copy() for i in visited_origin]
    visited[x][y]=True
    
    if l==k:
        if (x,y) == (0,c-1): 
            global count
            count+=1
        return

    vector = [(1,0),(-1,0),(0,1),(0,-1)]
    for v in vector:
        v1,v2 = v
        nx,ny = x+v1,y+v2
        if 0<=nx<r and 0<=ny<c and not visited[nx][ny]:
            dfs(nx,ny,l+1,visited)

dfs(r-1,0,1,visited_p)
print(count)