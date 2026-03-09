# 1.使用datetime模块获取当前时间
# 2.输出距离2024年五一还有多少天
# 3.输出30天后的日期
# 4.获取当前时间，将该时间写入到time.txt文件中
# 5.输出10天前的日期
# 6.输入某年某月某日，输出该日期是星期几
# 7.读取文件dt.txt，将读取的内容年月日进行输出
# 8.将上题读取到的内容时分秒进行输出
# 9.读取文件dttime.txt，输出两个时间相差多少天

import datetime, time,calendar

# 1.使用datetime模块获取当前时间
# time_now = datetime.datetime.now()
# print(time_now)

# 2.输出距离2024年五一还有多少天
# # 今天时间
# current_day = datetime.date.today()
# # 五一时间
# target_day = datetime.date(current_day.year, 5, 1)
#
# if current_day > target_day:
#     target_day = datetime.date(current_day.year + 1, 5, 1)
#     print(f"今年的五一已过,等下一年的五一{target_day}")
#
# # 计算剩余天数
# remain_day = (target_day - current_day).days
# print(f"剩下{remain_day}天")

# 3.输出30天后的日期
# current_day = datetime.date.today()
#
# target_day = current_day + datetime.timedelta(30)
#
# target_day = target_day.strftime("%Y-%m-%d")
#
# print(f"30天后的日期是{target_day}")


# 4.获取当前时间，将该时间写入到time.txt文件中

# current_time = datetime.datetime.now()
# current_time = current_time.strftime("%Y-%m-%d %X")
#
# with open("time.txt", 'w') as tm:
#     tm.write(current_time)

# 5.输出10天前的日期

# current_day = datetime.date.today()
# pre_day = current_day - datetime.timedelta(10)
# pre_day = pre_day.strftime("%Y-%m-%d")
# print(pre_day)

# 6.输入某年某月某日，输出该日期是星期几
# try:
#     date_year = int(input("输入某年:"))
#     date_month = int(input("输入某月:"))
#     date_day = int(input("输入某日:"))
#
#     xing_qi = calendar.weekday(date_year, date_month, date_day)
#     print(f"星期{xing_qi + 1}")
# except:
#     print("你输入的年月日有问题,重新输入吧")
# finally:
#     print("计算完毕")


# 7.读取文件dt.txt，将读取的内容年月日进行输出
# with open("dt.txt", 'r') as dt:
#     dt_data = dt.read().strip()
#     dt_data = datetime.datetime.strptime(dt_data, "%Y-%m-%d %H:%M:%S")
#     print(f"{dt_data.year}年{dt_data.month}月{dt_data.day}日")

# 8.将上题读取到的内容时分秒进行输出
# with open("dt.txt", 'r') as dt:
#     dt_data = dt.read().strip()
#     dt_data = datetime.datetime.strptime(dt_data, "%Y-%m-%d %H:%M:%S")
#     print(f"时间为{dt_data.hour}:{dt_data.minute}:{dt_data.second}")

# 9.读取文件dttime.txt，输出两个时间相差多少天

# with open('dttime.txt', 'r') as dtt:
#     time_list = dtt.readlines()
#
#     time1 = datetime.datetime.strptime(time_list[0].strip(),"%Y-%m-%d")
#
#     time2 = datetime.datetime.strptime(time_list[1].strip(),"%Y-%m-%d")
#
#     cha_zhi = (time2 - time1).days
#
#     print(f"一共相差{cha_zhi}天")
#
#

# 算法题：
# 1.找出数组中只出现一次的数字。给定一个数组，其中除了两个数字只出现一次之外，其余数字都出现了两次。请找出这两个只出现一次的数字。
# 示例：输入 [1,2,2,3,4,4]，输出[1,3]
# 评分标准：
# a.自己分析时间复杂度（3分）
# b.结果正确（7分）
# num_list = [1, 2, 2, 3, 4, 4]
# num_set = set()
# for item in num_list:
#     if item in num_set:
#         num_set.remove(item)
#     else:
#         num_set.add(item)
#
# for item in num_set:
#     print(item, end="\t")
