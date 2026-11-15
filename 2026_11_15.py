# https://school.programmers.co.kr/learn/courses/30/lessons/468373

def solution(n,infection,edges,k):
    # info[start][type]=[end]
    info = [[[] for _ in range(4)] for _ in range(n+1)]
    for e in edges:
        st,en,ty = e
        info[st][ty].append(en)
        info[en][ty].append(st)
    '''
    for i in range(len(info)):
        for j in range(len(info[i])):
            if info[i][j]:
                print(f"({i},{j}):",end = ' ')
                for p in info[i][j]: print(p,end=' ')
                print()
    '''
    # pipe type dfs
    def dfs(type,depth,infected,branch):
        queue = list(infected)
        for i in queue:
            for j in info[i][type]:
                if j not in infected:
                    infected.add(j)
                    queue.append(j)
        if depth==k: # max depth reached
            print(branch,infected)
            return len(infected)
        # next depth
        l = []
        for i in range(1,4):
            if type!=i: l.append(dfs(i,depth+1,infected.copy(),branch+[i]))
        return max(l)

    return dfs(0,0,set([infection]),[])

edges = [[1, 2, 1], [1, 3, 1], [1, 4, 3], [1, 5, 2], [5, 6, 1], [5, 7, 1], [2, 8, 3], [2, 9, 2], [9, 10, 1]]
print(solution(10,1,edges,2))