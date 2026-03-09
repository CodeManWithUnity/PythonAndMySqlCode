import re

# 1.使用正则表达式匹配出以下字符中的所有时间并输出：
# s1="se234 2022-02-09 07:30:56 1987-11-18 13:14:28"
s1 = "se234 2022-02-09 07:30:56 1987-11-18 13:14:28"
s1time_list = re.findall(r"\d{4}-\d{2}-\d{2}\s\d{2}:\d{2}:\d{2}", s1)
print(s1time_list)

# 2.将字符串s2="xiasd@163.com,sdlfkj@.com，sdflkj@180.com solodfdsf@123.com，sdlfjxiaori@139.com，saldkfj.com oisdfo@.sodf.com.com"中的邮箱编号匹配出并输出（正确的邮箱@后面有数字）
s2 = "xiasd@163.com,sdlfkj@.com，sdflkj@180.com solodfdsf@123.com，sdlfjxiaori@139.com，saldkfj.com oisdfo@.sodf.com.com"
s2ema_list = re.findall(r"\w+@\d+\.\w+", s2)
print(s2ema_list)

# 3.创建字符串interview_time = '第一次面试的时间为是2022-5-7 ,第二次面试的时间是2022-5-21'，使用正则匹配出第一次面试的时间和第二次面试的时间
interview_time = '第一次面试的时间为是2022-5-7 ,第二次面试的时间是2022-5-21'
interview_time_list = re.findall(r"\w+(\d{4}-\d{1,2}-\d{1,2})", interview_time)
print(interview_time_list)

# 4.定义一个字符串s3，字符串内容：“卢锡安的手机号是：13620238888，邮箱是：luxian@163.com，生日是：1988/09/18，天生愚钝，只能记住π的小数点后5位：3.14159”

s3 = "卢锡安的手机号是：13620238888，邮箱是：luxian@163.com，生日是：1988/09/18，天生愚钝，只能记住π的小数点后5位：3.14159"
# 5.请用正则匹配出卢锡安的姓名，并输出

s3name = re.search(r"(\w+)的手机号", s3)
print(s3name.group(1))

# 6.请用正则匹配出卢锡安的手机号，并输出
s3tel = re.search(r"手机号是[：|:](\d{11})", s3)
print(s3tel.group(1))

# 7.请用正则匹配出卢锡安的邮箱，并输出
s3ema = re.search("邮箱是[:|：](\w+@\d+\.\w+)", s3)
print(s3ema.group(1))
# 8.请用正则匹配出卢锡安的生日，并输出
s3birth = re.search("生日是[:|：](\d{4}\/\d{1,2}\/\d{1,2})", s3)
print(s3birth.group(1))

# 9.请用正则匹配出卢锡安能记住的π值，并输出
s3pai_value = re.search(r"\w+[:|：](\d\.\d+)", s3)
print(s3pai_value.group(1))

# 算法题：
# 1.给定长度为偶数的整数数组nums，你的任务是将这些数分成 n 对, 例如 (a1, b1), (a2, b2), ..., (an, bn) ，使得从 1 到 n 的 min(ai, bi) 总和最大。返回该最大总和。
# 示例 1：
# 输入：nums = [1,4,3,2]
# 输出：4
# 解释：所有可能的分法（忽略元素顺序）为：
# (1, 4), (2, 3) -> min(1, 4) + min(2, 3) = 1 + 2 = 3
# (1, 3), (2, 4) -> min(1, 3) + min(2, 4) = 1 + 2 = 3
# (1, 2), (3, 4) -> min(1, 2) + min(3, 4) = 1 + 3 = 4
# 所以最大总和为 4
# 示例 2：
# 输入：nums = [6,2,6,5,1,2]
# 输出：9
# 解释：最优的分法为 (2, 1), (2, 5), (6, 6). min(2, 1) + min(2, 5) + min(6, 6) = 1 + 2 + 6 = 9
# 评分标准：
# a.自己分析时间复杂度（3分）
# b.结果正确（7分）
nums = [6, 2, 6, 5, 1, 2]


def min_addnum(nums):
    numsLength = len(nums)
    total = 0
    list.sort(nums)
    for i in range(0, numsLength, 2):
        total += min(nums[i], nums[i + 1])
    return total


print(min_addnum(nums))


# 时间复杂度是(O(n)*logn)


# 1.编写一个算法来判断一个数 n 是不是快乐数。对于一个正整数，每一次将该数替换为它每个位置上的数字的平方和，
# 然后重复这个过程直到这个数变为 1，也可能是无限循环但始终变不到 1。如果可以变为 1，那么这个数就是快乐数。
# 例如，n = 19，返回 True，因为 1^2 + 9^2 = 82，8^2 + 2^2 = 68，6^2 + 8^2 = 100，1^2 + 0^2 + 0^2 = 1。
# 评分标准：
# a.自己分析时间复杂度（2分）
# b.结果正确（3分）

def is_happy(n):
    seen = set()
    while n != 1 and n not in seen:

        square_num = 0
        while n > 0:
            # 个 -> 十 -> 百 ->千
            n = n % 10
            square_num += n ** 2
            n = n // 10
        n = square_num
        seen.add(n)
    return n == 1


is_happy_num = is_happy(19)
print(is_happy_num)
# 时间复杂度 ologn