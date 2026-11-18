#现有 N 名同学参加了期末考试，并且获得了每名同学的信息：语文、数学、英语成绩（均为不超过 150 的自然数）。
# 如果某对学生 ⟨i,j⟩ 的每一科成绩的分差都不大于 5，且总分分差不大于 10，那么这对学生就是“旗鼓相当的对手”。
# 现在想知道这些同学中，有几对“旗鼓相当的对手”？同样一个人可能会和其他好几名同学结对。
#输入格式：第一行一个正整数 N。接下来 N 行，每行三个整数，其中第 i 行表示第 i 名同学的语文、数学、英语成绩。最先读入的同学编号为 1。
#输出格式：输出一个整数，表示“旗鼓相当的对手”的对数。


n=int(input())
score=[]
for i in range(n):
    temp=list(map(int,input().split()))
    total=sum(temp)
    temp.append(total)
    score.append(temp)
num=0
for i in range(n-1):
    for j in range(i+1,n):
        a=abs(score[i][0]-score[j][0])
        b=abs(score[i][1]-score[j][1])
        c=abs(score[i][2]-score[j][2])
        d=abs(score[i][3]-score[j][3])
        if a<=5 and b<=5 and c<=5 and d<=10:
            num+=1
print(num)


n = int(input())
students = []
for _ in range(n):
    c, m, e = map(int, input().split())
    # 存成 [语文, 数学, 英语, 总分]
    students.append([c, m, e, c + m + e])

ans = 0
for i in range(n):
    for j in range(i + 1, n):
        s1, s2 = students[i], students[j]
        # 总分差 <= 8 且 单科差 <= 5
        if abs(s1[3] - s2[3]) <= 8 and \
           abs(s1[0] - s2[0]) <= 5 and \
           abs(s1[1] - s2[1]) <= 5 and \
           abs(s1[2] - s2[2]) <= 5:
            ans += 1
print(ans)
