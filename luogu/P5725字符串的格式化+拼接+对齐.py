#模仿例题，打印出不同方向的正方形，然后打印三角形矩阵。中间有个空行。
#输入格式:输入矩阵的规模，不超过 9。
#输出格式:输出矩形和三角形。
#输入：4
#01020304
#05060708
#09101112
#13141516

#      01
#    0203
#  040506
#07080910

n=int(input())
a=b=1
x=""
for i in range(n):
    for j in range(n):
        print("{:02}".format(a),end="")
        a+=1
    print()
print()
for i in range(n):
    row=[]
    for j in range(i+1):
        row.append(f"{b:02d}")
        b+=1
    print("".join(row).rjust(n*2))


n = int(input())

# 第一部分：正方形（数字连在一起，没有空格）
a = 1
for i in range(n):
    row = []
    for j in range(n):
        row.append(f"{a:02d}") # 02d 代表保留2位，不足补0
        a += 1
    print("".join(row)) # 用空字符串无缝拼接

print() # 中间的空行

# 第二部分：右对齐三角形
b = 1
for i in range(n):
    row = []
    for j in range(i + 1):
        row.append(f"{b:02d}")
        b += 1
    
    # 拼接后，用 rjust 在左边补空格，总宽度为 n*2（因为每个数字占2个字符）
    print("".join(row).rjust(n * 2))