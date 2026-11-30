# https://acmicpc.net/problem/1068

n = int(input())
children = [[] for _ in range(n)] #children[i]=노드i의 자식들
parent = list(map(int,input().split()))
leaf = set(range(n))
for i in range(len(parent)):
    if parent[i]>=0:
        children[parent[i]].append(i)
        if parent[i] in leaf: leaf.remove(parent[i])

start = int(input())
if parent[start] != -1:
    children[parent[start]].remove(start)

# dfs
queue = [start]
while queue:
    i = queue.pop()
    leaf.discard(i)
    queue.extend(children[i])
if parent[start]!=-1 and not children[parent[start]]: 
    leaf.add(parent[start])
print(len(leaf))