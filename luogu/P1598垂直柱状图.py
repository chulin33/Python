#写一个程序从输入文件中去读取四行大写字母（全都是大写的，每行不超过 100 个字符），然后用柱状图输出每个字符在输入文件中出现的次数。严格地按照输出样例来安排你的输出格式。
#输入格式:四行字符，由大写字母组成，每行不超过 100 个字符。
#输出格式:由若干行组成，前几行由空格和星号组成，最后一行则是由空格和字母组成的。在任何一行末尾不要打印不需要的多余空格。不要打印任何空行。
#输入输出样例
#THE QUICK BROWN FOX JUMPED OVER THE LAZY DOG.
#THIS IS AN EXAMPLE TO TEST FOR YOUR
#HISTOGRAM PROGRAM.
#HELLO!
#输出

#                            *
#                            *
#        *                   *
#        *                   *     *   *
#        *                   *     *   *
#*       *     *             *     *   *
#*       *     * *     * *   *     * * *
#*       *   * * *     * *   * *   * * * *
#*     * * * * * *     * * * * *   * * * *     * *
#* * * * * * * * * * * * * * * * * * * * * * * * * *
#A B C D E F G H I J K L M N O P Q R S T U V W X Y Z

text=""
for _ in range(4):
    text+=input()
letters=[char for char in text if "A"<=char<="Z"]
book={}
for i in range(65,91):
    char=chr(i)
    book[char]=letters.count(char)

height=max(book.values())

for h in range(height,0,-1):
    for i in range(65,91):
        char=chr(i)
        if book[char]>=h:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
bottom=[chr(i) for i in range(65,91)]
print(" ".join(bottom))


import sys

# 读入所有行，一次性拼成字符串（这是最稳妥的读法，不怕输入有多行空格）
text = sys.stdin.read()

# 统计 A-Z
counts = {}
for i in range(65, 91):
    char = chr(i)
    counts[char] = text.count(char)

max_height = max(counts.values())

# 画图：从最高层往下画
for h in range(max_height, 0, -1):
    for i in range(65, 91):
        char = chr(i)
        if counts[char] >= h:
            print("* ", end="") # 星号+空格，占两个字符宽
        else:
            print("  ", end="") # 两个空格，占两个字符宽
    print() # 这一行画完，换行

# 最后一行 A B C ... Z，每个字母之间一个空格
bottom = [chr(i) for i in range(65, 91)]
print(" ".join(bottom))