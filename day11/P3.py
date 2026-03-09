import re
# 1.使用正则表达式匹配出以下字符中的所有日期并输出：s1="se234 2022-02-09 07:30:56 1987-11-18 13:14:28"

# s1 = "se234 2022-02-09 07:30:56 1987-11-18 13:14:28"
# data = re.findall(r"\d{4}-\d{2}-\d{2}\s\d{2}:\d{2}:\d{2}",s1)
# for item in data:
#     print(item)


# 2.将字符串s2="xiasd@163.com,sdlfkj@.com，sdflkj@180.com solodfdsf@123.com，sdlfjxiaori@139.com，saldkfj.com oisdfo@.sodf.com.com"中的邮箱编号匹配出并输出（正确的邮箱@后面有数字）
# s2 = "xiasd@163.com,sdlfkj@.com，sdflkj@180.com solodfdsf@123.com，sdlfjxiaori@139.com，saldkfj.com oisdfo@.sodf.com.com"
#
# emas = re.findall(r"\w+?@\d+?\.com", s2)
#
# for item in emas:
#     print(item)


# 3.创建字符串interview_time = '第一次面试的时间为是2022-5-7 ,第二次面试的时间是2022-5-21'，使用正则匹配出第一次面试的时间和第二次面试的时间
# interview_time = '第一次面试的时间为是2022-5-7 ,第二次面试的时间是2022-5-21'
# interview_times = re.findall(r"\w+?是(\d{4}-\d{1,2}-\d{1,2})",interview_time)
# # print(interview_time1.group(1))
# for time in interview_times:
#     print(time)

# 4.定义一个字符串s3，内容为‘姜承録作为一个韩国人，却为中国电竞行业有着巨大的贡献。他的年龄为20岁，手机号为13678954621，生日为1998-5-24，邮箱为theshy@163.com’
s3 = "姜承録作为一个韩国人，却为中国电竞行业有着巨大的贡献。他的年龄为20岁，手机号为13678954621，生日为1998-5-24，邮箱为theshy@163.com"

# 5.使用正则表达式匹配出他的姓名，并输出
# name = re.search(r"(\w+)作为一个", s3)
# print(name.group(1))

# 6.使用正则表达式匹配出他的年龄，并输出

# age = re.search(r"年龄为(\d+)", s3)
# print(age.group(1))

# 7.使用正则表达式匹配出他的电话号码，并输出
# tel = re.search(r"\w+?(\d{11})",s3)
# print(tel.group(1))



# 8.使用正则表达式匹配出他的生日，并将生日转换成时间组输出

# birth = re.search(r"\w+?(\d{4}-\d{1,2}-\d{1,2})",s3)
# print(birth.group(1))


# 9.使用正则表达式匹配出他的邮箱，并输出
# ema = re.search(r"\w+?为(\w+@\d{1,}\.com)",s3)
# print(ema.group(1))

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