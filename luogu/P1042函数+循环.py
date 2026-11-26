#华华通过以下方式进行分析，首先将比赛每个球的胜负列成一张表，然后分别计算在 11 分制和 21 分制下，双方的比赛结果（截至记录末尾）。
#比如现在有这么一份记录，（其中 W 表示华华获得一分，L 表示华华对手获得一分）：WWWWWWWWWWWWWWWWWWWWWWLW
#在 11 分制下，此时比赛的结果是华华第一局 11 比 0 获胜，第二局 11 比 0 获胜，正在进行第三局，当前比分 1 比 1。而在 21 分制下，此时比赛结果是华华第一局 21 比 0 获胜，正在进行第二局，比分 2 比 1。如果一局比赛刚开始，则此时比分为 0 比 0。直到分差大于或者等于 2，才一局结束。
#注意：当一局比赛结束后，下一局立刻开始。
#你的程序就是要对于一系列比赛信息的输入（WL 形式），输出正确的结果。
#输入格式:每个输入文件包含若干行字符串，字符串由大写的 W 、 L 和 E 组成。其中 E 表示比赛信息结束，程序应该忽略 E 之后的所有内容。
#输出格式:输出由两部分组成，每部分有若干行，每一行对应一局比赛的比分（按比赛信息输入顺序）。其中第一部分是 11 分制下的结果，第二部分是 21 分制下的结果，两部分之间由一个空行分隔。

import sys
text=sys.stdin.read()
def score(n):
    hua=rival=0
    for i in text:
        if i=="W":
            hua+=1
        if i=="L":
            rival+=1
        if i=="E":
            print(f"{hua}:{rival}")
            break
        if hua>=n and hua>rival:
            if hua-rival>=2:
                print(f"{hua}:{rival}")
                hua=rival=0
                continue
        if rival>=n and rival>hua:
            if rival-hua>=2:
                print(f"{hua}:{rival}")
                rival=hua=0
                continue

score(11)
print()
score(21)


import sys

# 【最简读入】把若干行输入一次性读完，按 'E' 切一刀取前半部分，并且干掉所有换行和空格
text = sys.stdin.read().split('E')[0].replace('\n', '').replace(' ', '')

def score(target):
    hua = rival = 0
    for c in text:
        if c == 'W':
            hua += 1
        elif c == 'L':
            rival += 1
            
        # 规则：有人达到目标分且分差 >= 2
        if (hua >= target or rival >= target) and abs(hua - rival) >= 2:
            print(f"{hua}:{rival}")
            hua = rival = 0  # 清零
            
    # 【残局收尾】循环结束，不管有没有打完，直接把剩下的比分打出来
    print(f"{hua}:{rival}")

# 运行 11 分制
score(11)
print()  # 题目要求空一行
# 运行 21 分制
score(21)