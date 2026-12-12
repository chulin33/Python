def is_prime(n):
    # 1. 排除小于 2 的数（0、1和负数都不是质数）
    if n < 2:
        return False
    # 2. 单独处理 2（2 是唯一的偶数质数）
    if n == 2:
        return True
    # 3. 排除大于 2 的所有偶数（遇到偶数直接判死刑，省去一半循环）
    if n % 2 == 0:
        return False
    
    # 4. 核心循环：从 3 开始，每次加 2（只查奇数），一直查到 根号n
    for i in range(3, int(n**0.5) + 1, 2):
        if n % i == 0:
            return False # 只要能被整除，就不是质数
            
    return True # 循环完都没被整除，那就是质数