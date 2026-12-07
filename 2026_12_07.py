# https://acmicpc.net/problem/1024

n,l = map(int,input().split())
int_list = [-1]
while l<=100:
    if ((2*n)-l*(l-1))%(2*l)==0:
        a = ((2*n)-l*(l-1))//(2*l)
        if a<0:
            l+=1
            continue
        int_list = list(range(a,a+l))
        break
    l+=1

for i in int_list: print(i,end=" ")
