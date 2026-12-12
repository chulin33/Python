#一年一度的“跳石头”比赛又要开始了！
#这项比赛将在一条笔直的河道中进行，河道中分布着一些巨大岩石。组委会已经选择好了两块岩石作为比赛起点和终点。在起点和终点之间，有 N 块岩石（不含起点和终点的岩石）。
#在比赛过程中，选手们将从起点出发，每一步跳向相邻的岩石，直至到达终点。
#为了提高比赛难度，组委会计划移走一些岩石，使得选手们在比赛过程中的最短跳跃距离尽可能长。由于预算限制，组委会至多从起点和终点之间移走 M 块岩石（不能移走起点和终点的岩石）。
#输入格式:第一行包含三个整数 L,N,M，分别表示起点到终点的距离，起点和终点之间的岩石数，以及组委会至多移走的岩石数。保证 L≥1 且 N≥M≥0。接下来 N 行，每行一个整数，第 i 行的整数 D 
#(0<D<L)， 表示第 i 块岩石与起点的距离。这些岩石按与起点距离从小到大的顺序给出，且不会有两个岩石出现在同一个位置。
#输出格式:一个整数，即最短跳跃距离的最大值。

L,N,M=map(int,input().split())
dist=[]
for i in range(N):
    dist.append(int(input()))
dist.append(L)

def check(mid):
    now=0
    remove=0
    for stone in dist:
        if stone-now < mid:
            remove+=1
        else:
            now=stone

    if remove <= M:
        return True
    else:
        return False

left=0
right=L
ans=0
while left <= right:
    mid=(left+right)//2
    if check(mid):
        ans=mid
        left=mid+1
    else:
        right=mid-1

print(ans)


L, N, M = map(int, input().split())
dist = [0]  # 把起点放进去
for _ in range(N):
    dist.append(int(input()))
dist.append(L)  # 把终点放进去

# 二分模板
left, right = 0, L
ans = 0

while left <= right:
    mid = (left + right) // 2
    
    # check(mid) 验证：假设最短距离为 mid
    now = 0  # 当前落脚点
    remove = 0
    for stone in dist[1:]:  # 跳过起点0
        if stone - now < mid:
            remove += 1  # 太近了，搬走
        else:
            now = stone  # 够远，跳过去
            
    if remove <= M:  # 搬走的石头没超标
        ans = mid      # 记录下这个可行的距离
        left = mid + 1 # 尝试找更大的距离
    else:
        right = mid - 1 # 距离太大不行，缩小

print(ans)