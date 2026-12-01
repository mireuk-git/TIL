# https://acmicpc.net/problem/1043

from collections import deque

n,m = map(int,input().split())
s = list(map(int,input().split()))
danger = set(s[1:])

party = [] #party[i] = [total_people,[attendance]]
attend = [[]for _ in range(n+1)] 
for i in range(m):
    party.append(list(map(int,input().split())))
    for j in party[i][1:]:
        attend[j].append(i)

# bfs, queue=danger
lies = set(range(m))
queue = deque(list(danger))
while queue:
    i=queue.popleft()
    for p in attend[i]:
        if p in lies:
            lies.remove(p)
            for j in party[p][1:]:
                if j not in danger:
                    danger.add(j)
                    queue.append(j)
            
print(len(lies))
