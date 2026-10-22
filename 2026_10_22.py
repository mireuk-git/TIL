# https://school.programmers.co.kr/learn/courses/30/lessons/17679

def solution(m,n,board):
    board = [[c for c in i]for i in board]
    erased = [[False]*n for _ in range(m)]
    while True:
        stop = True
        # 삭제 여부 확인
        for i in range(m-1):
            for j in range(n-1):
                if board[i][j]!=-1 and len(set([board[i][j],board[i+1][j],board[i][j+1],board[i+1][j+1]]))==1:
                    # erased에 표시
                    stop = False
                    erased[i][j]=True
                    erased[i][j+1]=True
                    erased[i+1][j]=True
                    erased[i+1][j+1]=True
        if stop: break
        # 중력 적용
        for j in range(n):
            index = m-1
            for i in range(m-1,-1,-1):
                if not erased[i][j]: 
                    board[index][j] = board[i][j]
                    erased[index][j] = False
                    index-=1
            for i in range(index+1):
                erased[i][j]=True
                board[i][j]=-1
    # erased 개수 확인
    result=0
    for i in erased:
        for j in i:
            if j: result+=1
    return result

board = ["TTTANT","RRFACC","RRRFCC","TRRRAA","TTMMMF","TMMTTJ"]
print(solution(6,6,board))