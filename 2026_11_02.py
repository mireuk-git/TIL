# https://school.programmers.co.kr/learn/courses/30/lessons/389480
'''
def solution(info, n, m):
    # goal: minimum value of a
    min_a = 121
    end = len(info)

    # a,b < n,m
    # binary(tf) dfs
    stack = [(0,0,0)] #(i,a,b)
    while stack:
        i,a,b = stack.pop()
        if i == end: # end of branch
            if a<min_a: min_a = a
            continue
        # a acts
        if a + info[i][0] < n: # a is safe
            if a + info[i][0] <= min_a: #branch worthy to search
                stack.append((i+1,a+info[i][0],b))
        if b+info[i][1]<m: # b is safe: can act
            stack.append((i+1,a,b+info[i][1]))
    if min_a == 121: return -1
    return min_a

info = [[3, 3], [3, 3]]
print(solution(info,6,1))
'''

def solution(info, n, m):
    end = len(info)
    dp = [[[False]*m for _ in range(n)] for _ in range(end)]
    # dp[i][a][b]: i 시점에서 단서쌍이 (a,b)인 조합이 가능한가
    # 자동으로 검거 여부를 검증해 dp에 값을 입력하는 함수
    def set_value(i,a,b):
        if a<n and b<m: # 두명이 모두 검거되지 않으면
            dp[i][a][b] = True
    # dp 전이
    set_value(0,info[0][0],0)
    set_value(0,0,info[0][1])
    for i in range(1,end): # 단계별 진행
        curr_a = info[i][0]
        curr_b = info[i][1]
        for a in range(n):
            for b in range(m):
                # 이전 단계에서 가능한 모든 상태 확인, 전이
                if dp[i-1][a][b]:
                    set_value(i,a+curr_a,b)
                    set_value(i,a,b+curr_b)
    # 최적해 구하는 즉시 리턴
    for a in range(n):
        for b in range(m):
            if dp[end-1][a][b]:
                return a
    return -1

info = [[1, 1], [1, 1], [1, 1]]
print(solution(info,4,4))