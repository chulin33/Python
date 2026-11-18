#给出 n 和 n 个整数 a i，求这 n 个整数中的极差是什么。极差的意思是一组数中的最大值减去最小值的差。
#输入格式:第一行输入一个正整数 n，表示整数个数。第二行输入 n 个整数 a ，以空格隔开。
#输出格式:输出一个整数，表示这 n 个整数的极差。

n=int(input())
nums=list(map(int,input().split()))
result=max(nums)-min(nums)
print(result)

n = int(input())
# 忽略第一行的 n，直接读取第二行并转成整数列表
nums = list(map(int, input().split())) 
print(max(nums) - min(nums))