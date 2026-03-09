import re
# 1.使用正则表达式匹配出以下字符中的所有日期并输出：s1="se234 2022-02-09 07:30:56 1987-11-18 13:14:28"
# s1="se234 2022-02-09 07:30:56 1987-11-18 13:14:28"
# result = re.findall(r"\d{4}-\d{2}-\d{2}\s\d{2}:\d{2}:\d{2}", s1)
# for item in result:
#     print(item)

# 2.将字符串s2="xiasd@163.com,sdlfkj@.com，sdflkj@180.com solodfdsf@123.com，sdlfjxiaori@139.com，saldkfj.com oisdfo@.sodf.com.com"中的邮箱编号匹配出并输出（正确的邮箱@后面有数字）
# s2="xiasd@163.com,sdlfkj@.com，sdflkj@180.com solodfdsf@123.com，sdlfjxiaori@139.com，saldkfj.com oisdfo@.sodf.com.com"
# ema = re.findall(r"\b\w+?@\d{1,}\.com",s2)
# for item in ema:
#     print(item)

# 3.创建字符串interview_time = '第一次面试的时间为是2022-5-7 ,第二次面试的时间是2022-5-21'，使用正则匹配出第一次面试的时间和第二次面试的时间
# interview_time = '第一次面试的时间为是2022-5-7 ,第二次面试的时间是2022-5-21'
# interview_time1 = re.search(r"第一次面试的时间为是\d{4}-\d{1,}-\d{1,}", interview_time)
# print(interview_time1.group())
# interview_time2 = re.search(r"第二次面试的时间是\d{4}-\d{1,}-\d{1,}", interview_time)
# print(interview_time2.group())


# 4.读取文件st_msg.txt的内容，并保存在sm变量中
with open("st_msg.txt",'r',encoding="utf-8") as st:
    sm = st.read()
# 周杰，人工智能学院，年龄20，手机号13595675854，第一次周考的日期是：2023-03-27，他的邮箱是zhoujie@sina.com# 5.利用正则匹配出该学生的名字，并输出
# name = re.search(r"(^(.+?))(?=，人工智能学院)", sm)
# print(f"学生的名字是:{name.group(1)}")

# 6.利用正则匹配出该学生的年龄，并输出
# age = re.search(r"年龄(\d{2})", sm)
# print(f"该学生的年龄是:{age.group(1)}")
# 7.利用正则匹配出该学生的电话号码，并输出
# phone_num = re.search(r"手机号(\d+)",sm)
# print(f"该学生的电话号码是{phone_num.group(1)}")

# 8.利用正则匹配出该学生的第一次周考日期，并输出
# zhoukao_data = re.search(r"\W+(\d{4}-\d{2}-\d{2})",sm)
# print(f"该学生的第一次周考日期是{zhoukao_data.group(1)}")


# 9.利用正则匹配出该学生的邮箱，并输出
# ema = re.search(r"邮箱是(\w+?@\w+?\.com)",sm)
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