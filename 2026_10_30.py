from collections import deque

def solution(maps):
    n,m = len(maps),len(maps[0])
    # 방문 여부 및 최소 거리 저장
    visited = [[0]*m for _ in range(n)]
    visited[0][0]=1
    # 방향 벡터
    dx=[1,0,-1,0]
    dy=[0,1,0,-1]
    # BFS
    # 간 자리에 최소 거리 저장
    queue = deque([(0,0)])
    while queue:
        x,y = queue.popleft()
        # 도착
        if (x,y) == (n-1,m-1): return visited[x][y]
        for i in range(4):
            nx = x+dx[i]
            ny = y+dy[i]
            if 0<=nx<=n and 0<=ny<m:
                if maps[nx][ny]==1 and visited[nx][ny]==0:
                    visited[nx][ny] = visited[x][y]+1
                    queue.append((nx,ny))
    return -1