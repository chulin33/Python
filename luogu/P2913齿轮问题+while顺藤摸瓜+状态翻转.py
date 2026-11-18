#约翰有一个过时的收割机，需要在它的各种滑轮上装配皮带才能让收割机的各个部分运作起来.引擎能够驱动滑轮1向顺时针方向转动，
#滑轮1通过一条皮带又连接到滑轮2.滑轮2又通过一 条皮带连接到滑轮3，等等，总共有N(2 <= N <= 1000)个滑轮和N - 1条皮带.
#皮带连接两个滑轮有两种方式：直接连接和交叉连接.直接连接的两个滑轮旋转方向相同， 即同为顺时针或同为逆时针.交叉连接的两个滑轮旋转方向相反.
#现在给出一个列表，里面列出所有皮带的连接方式.已经知道滑轮1被引擎驱动着向顺时针方 向转动.每一条皮带由下面三个数定义：
#•驱动滑轮S，输入驱动力的滑轮.
#•被驱动滑轮D;，被驱使转动的滑轮.
#•连接类型C，0表示直接连接，1表示交叉连接.
#不幸的是，约翰的这个列表中，皮带的顺序是混乱的.所以请你写一个程序来求出滑轮N的 转动方向.
#输入格式:* Line 1: A single integer: N * Lines 2..N: Each line describes a belt with three integers: S_i, D_i, and C_i
#输出格式:* Line 1: A single integer that is the rotation direction for pulley N (0=clockwise, 1=counterclockwise)


n=int(input())
rhyme={}
for _ in range(n-1):
    s,d,c=map(int,input().split())
    rhyme[s]=(d,c)
current_pulley=1
type=0
while current_pulley!=n:
    next_pulley,c=rhyme[current_pulley]
    if c==1:
        type=1-type
    current_pulley=next_pulley
print(type)


n = int(input())
graph = {}
for _ in range(n - 1):
    u, v, c = map(int, input().split())
    # 记录每个滑轮连向的下一个滑轮，以及连接类型
    graph[u] = (v, c)

current = 1
direction = 0 # 0代表顺时针，1代表逆时针

while current != n:
    nxt, c = graph[current]
    if c == 1: # 交叉连接，方向反转
        direction = 1 - direction 
    current = nxt

print(direction)

