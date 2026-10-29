# https://school.programmers.co.kr/learn/courses/30/lessons/12973

def solution(s):
    stack = []
    for c in s:
        if len(stack)==0 or stack[-1]!=c:
            stack.append(c)
        else: stack.pop()
    if stack: return 0
    return 1

print(solution("baab"))