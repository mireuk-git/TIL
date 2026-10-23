# https://school.programmers.co.kr/learn/courses/30/lessons/17677

from collections import Counter

def solution(str1, str2):
    def jacad(string):
        string = string.upper()
        c = Counter()
        for i in range(len(string)-1):
            skip = False
            for j in range(2):
                if ord(string[i+j])<65 or ord(string[i+j])>90:
                    skip=True
            if skip: continue
            c+={string[i:i+2]:1}
        return c

    counter1 = jacad(str1)
    counter2 = jacad(str2)
    un = counter1 | counter2
    ints = counter1 & counter2

    if sum(un.values())==0: return 65536
    return int(sum(ints.values())/sum(un.values())*65536)

print(solution("E=M*C^2","e=m*c^2"))