# https://school.programmers.co.kr/learn/courses/30/lessons/42626
'''
def solution(scoville,k):
    scoville.sort()
    count = 0
    while len(scoville)>=2:
        if scoville[0]>=k: return count
        new_scoville = scoville[0]+scoville[1]*2
        scoville = [new_scoville] + scoville[2:]
        scoville.sort()
        count+=1
    return -1
'''
import heapq

def solution(scoville,k):
    heapq.heapify(scoville)
    count = 0
    while len(scoville)>=2:
        a = heapq.heappop(scoville)
        if a >= k: return count
        b = heapq.heappop(scoville)
        heapq.heappush(scoville,a+b*2)
        count+=1
    if heapq.heappop(scoville)>=k: return count
    return -1

scoville = [1,2,3,4]
print(solution(scoville,10))