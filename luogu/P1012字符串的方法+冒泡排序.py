#设有 n 个正整数,请将它们连接成一排，相邻数字首尾相接，组成一个最大的整数。
#输入格式:第一行有一个整数，表示数字个数 n。
#第二行有 n 个整数，表示给出的 n 个整数
# 输出格式：一个正整数，表示最大的整数。


n=int(input())
nums=input().split()
for i in range(n-1):
    for j in range(n-1-i):
        if int(nums[j]+nums[j+1])<int(nums[j+1]+nums[j]):
            temp=nums[j]
            nums[j]=nums[j+1]
            nums[j+1]=temp
print("".join(nums))


n = int(input())
nums = input().split()

# 冒泡排序
for i in range(n - 1):
    for j in range(n - 1 - i):
        # 如果 a+b < b+a，就把大的组合换到前面去
        if nums[j] + nums[j+1] < nums[j+1] + nums[j]:
            nums[j], nums[j+1] = nums[j+1], nums[j]

# 列表拼接成字符串并输出
print("".join(nums))