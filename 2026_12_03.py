# https://acmicpc.net/problem/1003

t = int(input())
dp = [[1,0],[0,1]]
for _ in range(t): 
    n = int(input())
    while len(dp)<=n:
        dp.append([dp[-1][0]+dp[-2][0], dp[-1][1]+dp[-2][1]])
    print(dp[n][0],dp[n][1])