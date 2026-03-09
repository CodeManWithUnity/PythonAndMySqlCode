import re

# 1.使用正则表达式匹配出以下字符中的所有时间并输出：s1="se234 2022-02-09 07:30:56 1987-11-18 13:14:28"
# s1="se234 2022-02-09 07:30:56 1987-11-18 13:14:28"
# result = re.findall(r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}", s1)
# for item in result:
#     print(item)

# 2.将字符串s2="xiasd@163.com,sdlfkj@.com，sdflkj@180.com solodfdsf@123.com，sdlfjxiaori@139.com，saldkfj.com oisdfo@.sodf.com.com"中的邮箱编号匹配出并输出（正确的邮箱@后面有数字）
# s2="xiasd@163.com,sdlfkj@.com，sdflkj@180.com solodfdsf@123.com，sdlfjxiaori@139.com，saldkfj.com oisdfo@.sodf.com.com"
#
# result = re.findall(r"\w+@\d+\.\w+", s2)
# for item in result:
#     print(item, end="\t")


# 3.创建字符串interview_time = '第一次面试的时间为是2022-5-7 ,第二次面试的时间是2022-5-21'，使用正则匹配出第一次面试的时间和第二次面试的时间
# interview_time = '第一次面试的时间为是2022-5-7 ,第二次面试的时间是2022-5-21'
#
# interview_time1 = re.search(r"第一次面试的时间为是\d{4}-\d{1}-\d{1}",interview_time)
# interview_time2 = re.search(r"第二次面试的时间是\d{4}-\d{1,2}-\d{1,2}",interview_time)
#
# print(interview_time1.group())
# print(interview_time2.group())

# 4.定义一个字符串s3，字符串内容：“卢锡安的手机号是：13620238888，邮箱是：luxian@163.com，生日是：1988/09/18，天生愚钝，只能记住π的小数点后5位：3.14159”
# s3 = "卢锡安的手机号是：13620238888，邮箱是：luxian@163.com，生日是：1988/09/18，天生愚钝，只能记住π的小数点后5位：3.14159"

# 5.请用正则匹配出卢锡安的姓名，并输出
# name = re.search(r"^(.+?)(?=的手机号)", s3)
# print("姓名:", name.group())
#

# 6.请用正则匹配出卢锡安的手机号，并输出

# phone_number= re.search(r"^(.+?)\d{11}", s3)

# print(phone_number.group())

# 7.请用正则匹配出卢锡安的邮箱，并输出
# ema = re.search(r"(邮箱是：\w+?@\d+\.com)", s3)
# print(ema.group())
# 8.请用正则匹配出卢锡安的生日，并输出
# birth = re.search(r"生日是：\d{4}/\d{2}/\d{2}",s3)
# print(birth.group())
# 9.请用正则匹配出卢锡安能记住的π值，并输出
# pai_value = re.search(r"只能记住π的小数点后5位[：:]\s*\d{1}\.\d{5}",s3)
# print(pai_value.group())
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

# nums_list = [6, 2, 6, 5, 1, 2]
#
#
# def calculate(num_list):
#     list.sort(num_list)
#     nums = []
#     for i in range(0, len(nums_list), 2):
#         num_dui = [num_list[i], nums_list[i + 1]]
#         nums.append(num_dui)
#
#     total = 0
#     for item in nums:
#         min_num = min(item[0], item[1])
#         total += min_num
#     return total
#
#
# print(f"最大总和是:{calculate(nums_list)}")

# 时间复杂度是O(n log n)(list.sort())

# b.结果正确（7分）
