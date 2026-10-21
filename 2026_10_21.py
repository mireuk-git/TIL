# https://school.programmers.co.kr/learn/courses/30/lessons/17683

def solution(m,musicinfos):
    def convert_notes(notes): # 멜로디 가공
        mapping = {"C":'a',"C#":'b',"D":'c',"D#":'d',"E":'e',"F":'f',"F#":'g',"G":'h',"G#":'i',"A":'j',"A#":'k',"B":'l'}
        melody = ""
        i = 0
        while i<len(notes):
            if i<len(notes)-1 and notes[i+1]=='#':
                melody+=mapping[notes[i:i+2]]
                i+=1
            else: melody+=mapping[notes[i]]
            i+=1
        return melody

    m = convert_notes(m)
    result = ["",0] #[name,length], length가 최대인 값만 저장
    for i in range(len(musicinfos)):
        musicinfos[i] = musicinfos[i].split(",")
        for j in range(2): # 시간 정수화
            h,min = map(int,musicinfos[i][j].split(":"))
            min+=h*60
            musicinfos[i][j]=min
        length = musicinfos[i][1] - musicinfos[i][0] # 재생 시간
        # 재생 구간 구하기
        # 라디오에서 재생된 기간이 더 길때만
        if length > result[1]:
            melody = convert_notes(musicinfos[i][3])
            n = len(melody)
            played = melody*(length//n)+melody[:length%n]
            if m in played:
                result = [musicinfos[i][2],length]
    if result[0] == "": return "(None)"
    return result[0]

m = "ABC"
musicinfos = ["12:00,12:14,HELLO,C#DEFGAB", "13:00,13:05,WORLD,ABCDEF"]
print(solution(m,musicinfos))