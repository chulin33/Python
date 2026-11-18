#笨小猴的词汇量很小，所以每次做英语选择题的时候都很头疼。但是他找到了一种方法，经试验证明，用这种方法去选择选项的时候选对的几率非常大！
#这种方法的具体描述如下：假设 maxn 是单词中出现次数最多的字母的出现次数，minn 是单词中出现次数最少的字母的出现次数，
# 如果 maxn−minn 是一个质数，那么笨小猴就认为这是个 Lucky Word，这样的单词很可能就是正确的答案。
#输入格式:一个单词，其中只可能出现小写字母，并且长度小于 100。
#输出格式:共两行，第一行是一个字符串，假设输入的单词是 Lucky Word，那么输出 Lucky Word，否则输出 No Answer；
# 第二行是一个整数，如果输入的单词是 Lucky Word，输出 maxn−minn 的值，否则输出 0。

from collections import Counter
import math
s=input()
counts=Counter(s)
maxn=max(counts.values())
minn=min(counts.values())
a=maxn-minn
def is_prime(n):
    if n<2:
        return False
    if n==2:
        return True
    if n%2==0:
        return False
    for i in range(3,int(n**0.5)+1,2):
        if n%i==0:
            return False
    return True
if is_prime(a):
    print("Lucky Word")
    print(a)
else:
    print("No Answer")
    print("0")


from collections import Counter

s = input()
counts = Counter(s) # 自动统计所有字母出现的次数

# 拿出最大和最小的次数
diff = max(counts.values()) - min(counts.values())

# 判断 diff 是不是质数
is_prime = diff >= 2
for i in range(2, int(diff**0.5) + 1):
    if diff % i == 0:
        is_prime = False
        break

if is_prime:
    print("Lucky Word")
    print(diff)
else:
    print("No Answer")
    print(0)