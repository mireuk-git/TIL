# https://acmicpc.net/problem/1025

n,m = map(int,input().split())
mat = [input() for _ in range(n)]

answer = -1

for i in range(n):
    for j in range(m):
        for dx in range(-n,n):
            for dy in range(-m,m):
                x,y = i,j
                num=0
                while 0<=x<n and 0<=y<m:
                    num=num*10+int(mat[x][y])

                    r = int(num**0.5)
                    if r*r == num:
                        answer = max(answer,num)

                    if dx==0 and dy==0: break
                    x+=dx
                    y+=dy
print(answer)