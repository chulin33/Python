#因为 151 既是一个质数又是一个回文数（从左到右和从右到左是看一样的），所以 151 是回文质数。
#写一个程序来找出范围 [a,b](5≤a<b≤100,000,000)（一亿）间的所有回文质数。
#输入格式:第一行输入两个正整数 a 和 b。
#输出格式:输出一个回文质数的列表，一行一个。
a,b=map(int,input().split())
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

rhyme=[]
for d1 in range(1,10,2):
    for d2 in range(10):
        num1=d1*100+d2*10+d1
        rhyme.append(num1)
for d1 in range(1,10,2):
    for d2 in range(10):
        for d3 in range(10):
            num2=d1*10000+d2*1000+d3*100+d2*10+d1
            rhyme.append(num2)
for d1 in range(1,10,2):
    for d2 in range(10):
        for d3 in range(10):
            for d4 in range(10):
                num3=d1*1000000+d2*100000+d3*10000+d4*1000+d3*100+d2*10+d1
                rhyme.append(num3)

result=[2,3,5,7,11]
for i in rhyme:
    if is_prime(i):
        result.append(i)

for j in result:
    if a<=j<=b:
        print(j)


import math

def is_palindrome(n):
    s = str(n)
    return s == s[::-1]

def is_prime(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(math.isqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    return True

a, b = map(int, input().split())

# 优化：限制上限，且在循环中跳过偶数位
for i in range(a, b + 1):
    if i > 10**7:  # 10^7 以后没有回文质数了
        break
    if len(str(i)) % 2 == 0 and i != 11:
        continue
    
    if is_palindrome(i) and is_prime(i):
        print(i)