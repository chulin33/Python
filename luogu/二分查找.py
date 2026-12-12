#基础二分查找（查找特定元素）
#使用场景：给你一个有序列表，让你找目标值的索引。找不到返回 -1。

def binary_search(nums, target):
    # left 和 right 代表搜索区间的左右边界
    left, right = 0, len(nums) - 1
    
    while left <= right:  # 注意是 <=
        # 计算中间索引（这样写可以防止数值过大溢出，虽然 Python 不太存在这个问题）
        mid = left + (right - left) // 2
        
        if nums[mid] == target:
            return mid       # 找到了，直接返回索引
        elif nums[mid] < target:
            left = mid + 1   # 目标在右半边，左边界收缩
        else:
            right = mid - 1  # 目标在左半边，右边界收缩
            
    return -1  # 循环结束还没找到，说明不存在


#二分答案（蓝桥杯最爱考的“真神”）
#使用场景：题目问“最大的最小值”或“最小的最大值”。
#它的核心逻辑不是找数组里的元素，而是对“答案”进行二分。

def check(mid):
    # 【核心逻辑】这里写判断条件
    # 如果能满足题目要求，返回 True；否则返回 False
    pass

# left 和 right 是答案的可能范围（比如跳石头的最短距离是 0 到总长度）
left = 0
right = 100000 

ans = -1 # 用来记录合法的答案

while left <= right:
    mid = (left + right) // 2
    
    if check(mid):
        ans = mid        # 这个答案可行，先记录下来
        left = mid + 1   # 题目要求“最大化”就移动左边界找更大的（如果求最小化，就 right = mid - 1）
    else:
        right = mid - 1  # 答案不可行，说明 mid 太大了，去左半边找

print(ans)
