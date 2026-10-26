# https://school.programmers.co.kr/learn/courses/30/lessons/42577

def solution(phone_book):
    phone_book.sort()
    for i in range(len(phone_book)-1):
        num1 = phone_book[i]
        num2 = phone_book[i+1]
        if num2[:len(num1)]==num1:
            return False
    return True

phone_book = ["12","123","1235","567","88"]    
print(solution(phone_book))