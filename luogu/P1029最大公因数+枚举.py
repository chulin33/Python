#输入两个正整数 x,y，求出满足下列条件的 P,Q 的个数：P,Q 是正整数。要求 P,Q 以 x为最大公约数，以 y为最小公倍数。试求：满足条件的所有可能的 P,Q 的个数。
#输入格式:一行两个正整数 x,y 
#输出格式:一行一个数，表示求出满足条件的 P,Q 的个数。


def gcd(a,b):
    while b!=0:
        a,b=b,a%b
    return a 
x,y=map(int,input().split())
if y%x!=0:
    print("0")
else:
    counts=0
    for P in range(x,y+1,x):
        if (x*y)%P==0:
            Q=(x*y)//P
            if gcd(P,Q)==x:
                counts+=1
    print(counts)


import math  # 导入 math 库，使用内置的 gcd 函数（也可以自己写）

x, y = map(int, input().split())

# 核心特判：如果 y 不能整除 x，必然无解
if y % x != 0:
    print(0)
else:
    counts = 0
    # 优化：P 必定是 x 的倍数，所以步长设为 x
    for P in range(x, y + 1, x):
        # 只有能整除，才能保证 Q 是一个真正的整数
        if (x * y) % P == 0:
            Q = (x * y) // P
            # 验证 P 和 Q 的最大公约数是不是 x
            if math.gcd(P, Q) == x:
                counts += 1
    print(counts)