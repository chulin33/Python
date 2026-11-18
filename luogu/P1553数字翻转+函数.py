#给定一个数，请将该数各个位上数字反转得到一个新数。这个数可以是小数，分数，百分数，整数。
#整数反转是将所有数位对调。
#小数反转是把整数部分的数反转，再将小数部分的数反转，不交换整数部分与小数部分。
#分数反转是把分母的数反转，再把分子的数反转，不交换分子与分母。
#百分数的分子一定是整数，百分数只改变数字部分。
#输入格式:一个实数 s
#输出格式:一个实数，即 s 的反转数


def rev(s):
    return str(int(s[::-1]))
s=input()
if "." in s:
    a,b=s.split(".")
    b2=rev(b)
    b3=b2
    if b2!="0":
        b3=b2.rstrip("0")
    print(rev(a)+"."+b3)
elif "/" in s:
    a,b=s.split("/")
    print(rev(a)+"/"+rev(b))
elif "%" in s:
    a=s[:-1]
    print(rev(a)+"%")
else:
    print(rev(s))


def rev(s):
    # 切片翻转 -> 转整数去前导0 -> 转回字符串
    return str(int(s[::-1]))

s = input()
if '.' in s:
    a, b = s.split('.')
    b2 = rev(b)
    # 如果是 "0" 就保留，否则去掉末尾的 "0"
    b3 = b2.rstrip('0') if b2 != "0" else "0"
    print(f"{rev(a)}.{b3}")
elif '/' in s:
    a, b = s.split('/')
    print(f"{rev(a)}/{rev(b)}")
elif '%' in s:
    a = s[:-1] # 切片去掉 '%'
    print(f"{rev(a)}%")
else:
    print(rev(s))