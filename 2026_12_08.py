# https://acmicpc.net/problem/1049

n,m = map(int,input().split())
pack_cost,sing_cost = [0]*m, [0]*m
for i in range(m):
    pack_cost[i],sing_cost[i] = map(int,input().split())
p,s = min(pack_cost),min(sing_cost)

cost = s*n
for i in range(n//6+2):
    cost = min(cost,p*i+s*max(0,(n-6*i)))
print(cost)