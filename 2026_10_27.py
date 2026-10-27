# https://school.programmers.co.kr/learn/courses/30/lessons/12981

def solution(n,words):
    played = set([words[0]])
    for i in range(1,len(words)):
        if words[i] in played or words[i][0]!=words[i-1][-1]:
            return [i%n+1,i//n+1]
        played.add(words[i])
    return [0,0]

words=["hello", "one", "even", "never", "now", "world", "draw"]
print(solution(2,words))