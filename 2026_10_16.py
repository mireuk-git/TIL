# https://school.programmers.co.kr/learn/courses/30/lessons/42584
'''
def solution(prices):
    period = []
    for i in range(len(prices)):
        period.append(0)
        for j in range(i+1,len(prices)):
            period[i]+=1
            if prices[i]>prices[j]: break
    return period

prices = [1, 2, 3, 2, 3]
print(solution(prices))
'''
# https://school.programmers.co.kr/learn/courses/30/lessons/17684
'''
def solution(msg):
    #1. 길이가 1인 모든 단어를 포함하도록 사전을 초기화
    dict = {chr(i+64):i for i in range(1,27)}
    n = len(msg)
    index = 27
    i = 0 #msg 내에서의 index
    max_kl = 1 #dict의 key의 최대 길이
    answer=[]
    while i<n:
        #2. 사전에서 현재 입력과 일치하는 가장 긴 문자열 w 찾기
        for kl in range(max_kl,0,-1):
            if msg[i:i+kl] in dict:
                w = msg[i:i+kl]
                #3. w에 해당하는 사전의 색인 번호 출력
                answer.append(dict[w])
                #4. 입력에서 처리되지 않은 다음 글자가 남아있다면 w+c에 해당하는 단어 사전에 등록
                i+=kl
                max_kl=max(kl+1,max_kl)
                if i<n: 
                    dict[w+msg[i]] = index
                    index+=1
                break
    return answer
'''

def solution(msg):
    #1. 길이가 1인 모든 단어를 포함하도록 사전을 초기화
    dictionary = {chr(i + 64): i for i in range(1, 27)}
    answer = []

    n = len(msg)
    i = 0
    next_index = 27
    max_len = 1

    while i < n:
        for length in range(max_len, 0, -1):
            word = msg[i:i + length]

            if word in dictionary:
                answer.append(dictionary[word])
                i += length
                max_len = max(max_len, length + 1)

                if i < n:
                    dictionary[word + msg[i]] = next_index
                    next_index += 1

                break

    return answer