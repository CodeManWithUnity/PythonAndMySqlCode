# 1.输出距离2024年十一还有多少天
import  datetime,time,calendar
#
# time1 = datetime.datetime(2024, 10, 1)
#
# time2_temp = datetime.datetime.now()
#
# time2 = datetime.datetime(time2_temp.year, time2_temp.month, time2_temp.day)
#
# cha_zhi = (time2 - time1).days
# print(f"一共相差{cha_zhi}天")
# 2.输出10天后的日期
import datetime,time

# current_day = datetime.date.today()
#
# target_day = current_day + datetime.timedelta(10)
#
# print(target_day)


# 3.使用datetime模块获取当前时间，将该时间写入到time.txt文件中

# current_time = datetime.datetime.now()
# print(current_time)
# current_time = datetime.datetime.strftime(current_time,"%Y-%m-%d %H:%M:%S")
# with open('time.txt','w+') as tm:
#     tm.write(current_time)

# 4.输出20天前的日期

# current_time = datetime.date.today()
#
# target_time = current_time - datetime.timedelta(20)
# print(target_time)

# 5.输入某年某月某日，输出该日期是星期几
# year = int(input("某年:"))
# month = int(input("某月:"))
# day = int(input("某日:"))
# print(f"今天是星期{calendar.weekday(year,month,day)+1}")

# 6.读取文件datetime.txt，输出距离该日期还有多少天

# with open("datetime.txt", 'r') as dtme:
#     dt_data = dtme.read().strip()
#
#     dt_data = datetime.datetime.strptime(dt_data,"%Y-%m-%d")
#
#     current_day = datetime.datetime.today()
#
#     if current_day > dt_data:
#         cha_zhi = current_day - dt_data
#     else:
#         cha_zhi = dt_data - current_day
#
#     print(f"距离该日期还有{cha_zhi.days}天")
# 7.读取文件datetm.txt，输出两个日期相差多少天
# with open('datetm.txt','r') as datt:
#     time_list = datt.readlines()
#     time1 = datetime.datetime.strptime(time_list[0].strip(),"%Y-%m-%d")
#     time2 = datetime.datetime.strptime(time_list[1].strip(),"%Y-%m-%d")
#     if time2 > time1:
#         cha_zhi = time2 - time1
#     else:
#         cha_zhi = time1 - time2
#
#     print(f"一共相差{cha_zhi.days}天")


# 8.输出上题中读到的第一个日期10天前的日期
# with open('datetm.txt','r') as datt:
#     time_list = datt.readlines()
#     time1 = datetime.datetime.strptime(time_list[0].strip(),"%Y-%m-%d")
#     time2 = datetime.date.strftime(time1 - datetime.timedelta(10), "%Y-%m-%d")
#     print(time2)
# 9.输出第7题中所读取到的第二个日期20天后的日期
# with open('datetm.txt','r') as datt:
#     time_list = datt.readlines()
#     time1 = datetime.datetime.strptime(time_list[1].strip(),"%Y-%m-%d")
#     time2 = datetime.date.strftime(time1 + datetime.timedelta(20), "%Y-%m-%d")
#     print(time2)


# 算法题：
# 1.找出数组中只出现一次的数字。给定一个数组，其中除了两个数字只出现一次之外，其余数字都出现了两次。请找出这两个只出现一次的数字。
# 示例：输入 [1,2,2,3,4,4]，输出[1,3]
# 评分标准：
# a.自己分析时间复杂度（3分）
# b.结果正确（7分）