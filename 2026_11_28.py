# https://acmicpc.net/problem/1058

n = int(input())
mat=[]
friends = [set([]) for _ in range(n)]
for i in range(n): 
    mat.append(input())
    for j in range(n):
        if mat[i][j]=='Y':
            friends[i].add(j)

friends2 = friends.copy()
for i in range(n):
    for j in list(friends[i]):
        friends2[i]=friends2[i].union(friends[j])
    if i in friends2[i]: friends2[i].remove(i)

count = [0]*n
for i in range(n):
    count[i] = len(friends2[i])
print(max(count))