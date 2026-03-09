# Time模块
# 3种时间表示形式：
# 1、timestamp时间戳：表示的是从1970年1月1日00:00:00开始按秒计算的偏移量。
# 2、struct_time时间组：即一种Python的数据结构，共有九个元素组，struct_time实例的各个属性都是只读的，不可修改。
# 3、format_time时间字符串：格式化时间，已格式化的结构使时间更具可读性。包括自定义格式和固定格式。
# 时间戳是计算机能够识别的时间：1547502837.0；
# 时间组则是用来操作时间：tm_year=2019, tm_mon=1, tm_mday=15, tm_hour=13,tm_min=53, tm_sec=36。
# 时间字符串是人能够看懂的时间：2019-01-15 13:53:36；
# %d	一个月中的第几天（01 - 31）
# %H	一天中的第几个小时（24小时制，00 - 23）
# %I	第几个小时（12小时制，01 - 12）
# %m	月份（01 - 12）
# %M	分钟数（00 - 59）
# %S	秒（01 - 61）
# %X	本地相应时间
# %Y	完整的年份
# %%	‘%’字符
# time.time()	返回时间戳（自1970-1-1 0:00:00 至今所经历的秒数）
# time.localtime([secs])	返回以指定时间戳对应的本地时间的 struct_time对象格式
# time.gmtime([secs])	返回指定时间戳对应的utc时间的 struct_time对象格式（与当前本地时间差8个小时）
# time.strptime(time_str, time_format_str)	将时间字符串转换为struct_time时间对象，
# 如：time.strptime('2017-01-13 17:07', '%Y-%m-%d %H:%M')
# time.mktime(struct_time_instance)	将struct_time对象实例转换成时间戳
# time.strftime(time_format_str, struct_time_instance)	将struct_time对象实例转换成字符串
# time.altzone	返回与utc时间的时间差，以秒为单位（西区该值为正，东区该值为负）。
# time.asctime([t])	将一个tuple或struct_time形式的时间转换为一个24个字符的时间字符串，
# 格式为: "Fri Aug 19 11:14:16 2016"。
# time.ctime([secs])	功能同上，将一个秒数时间戳表示的时间转换为一个表示当前本地时间的字符串。ctime(secs)等价于asctime(localtime(secs))
import time

# print(time.time())
# print(time.localtime(time.time()))
# print(time.gmtime(1772502405.899455))



# print(time.strftime("%Y-%m-%d:%H:%M:%S",time.localtime()))

# print(time.strftime("%Y:%m:%d:%X",time.localtime()))

# print(time.strptime("2026-03-03 10:05:13",'%Y-%m-%d %X'))

#把时间组转化为时间戳

# print(time.mktime(time.strptime("2026-03-03 10:05:13",'%Y-%m-%d %X')))


# print(time.asctime(time.localtime()))

# print(time.ctime(time.time()))

# print(time.gmtime())
# print(time.gmtime(time.time()))
# time.sleep(5)
# print("打印")


# 时间戳，时间组和时间字符串相互转换

#获取当前时间戳
# dt = time.time()

#转换成时间数组
# timeArray = time.localtime(dt)  #本地 时间组
# print(time.localtime(dt))
# timeArray = time.gmtime(dt) #UTC时间组
# print(time.gmtime(dt))

# print("时间数组：",timeArray)

#转换成格式化时间字符串（自己定义格式）

# print(time.strftime('%Y-%m-%d %X', time.localtime(dt)))
# timestr = time.strftime('%Y-%m-%d %H:%M:%S', timeArray)

#转换成固定格式的时间字符串 例如： "Fri Aug 19 11:14:16 2016"

# print(time.asctime(time.localtime(dt)))

# timestr = time.asctime(timeArray)
# print("时间串：",timestr)



# 给定时间，例如dt = "2016-05-05 20:28:54"
# 转换成时间数组。
# 转换成时间戳。
#
# dt = "2016-05-05 20:28:54"
#
#
# print(time.strptime(dt,"%Y-%m-%d %X"))
#
# print(time.mktime(time.strptime(dt,"%Y-%m-%d %X")))

# Time模块


# calendar日历模块
import calendar

# firstweekday()	返回一周的第一天，0是星期一，…，6为星期日
# print(calendar.firstweekday())

# setfirstweekday(firstweekday)	指定一周的第一天，0是星期一，…，6为星期日

# isleap(year)	判断指定是否是闰年，闰年为True，平年为False

# leapdays(y1, y2)	返回y1与y2年份之间的闰年数量，y1与y2皆为年份。包括起始年，不包括结束年

# weekday(year, month, day)	获取指定日期为星期几

# prmonth(theyear, themonth, w=0, l=0)	返回指定的年份和月份的日历，theyear指定年份，themonth指定月份，w每个单元格宽度，默认0

# prcal(year, w=0, l=0, c=6, m=3)	返回指定的日历，w每个单元格宽度，默认0，c表示月与月之间的间隔宽度，默认为6，m表示将12个月分为m列

# itermonthdates(year, month)	获取一个月日期的迭代器，此迭代器会返回指定月份的所有日期，

# 包括月份开始那周的所有日期和月份结束那周的所有日期

# calendar日历模块

# firstweekday() 返回一周的第一天
import calendar
# print(calendar.firstweekday())

# 将星期日设置为一周第一天
# calendar.setfirstweekday(firstweekday = 6)
# print(calendar.firstweekday())

# 获取指定星期为星期几
# print(calendar.weekday(2019, 4, 12))

# 返回指定年的某月
# print(calendar.month(2019, 4))
# 打印指定年的某月
# prmonth()
# calendar.prmonth(2019, 4)

# 返回指定年的日历
# calendar(year[, w=2, l=1, c=6, m=3])
# 打印指定年的日历
# prcal(year [, w=0, l=0，c=6, m=3] )
#     w每个单元格宽，
#     l每列换l行,
#     c表示月与月之间的间隔宽度，
#     m表示将12个月分为m列

# print(calendar.calendar(2019))
# calendar.prcal(2019)

# 根据用户给定年月打印相应的日历表
# 函数名get_calendar_ym(year,month)。
# 函数中参数信息year默认2019，月份默认1
# 提示：使用calendar模块中的calendar.month方法


# def get_calendar_ym(year=2019, month=1):
#     calendar.prmonth(year, month)




# isleap(year) 判断指定是否是闰年，闰年为True，平年为False
# print(calendar.isleap(2026))

# leapdays(y1, y2)  返回y1与y2年份之间的闰年数量，y1与y2皆为年份。包括起始年，不包括结束年。
# print(calendar.leapdays(2000,2026))

# monthrange(year,  month)  以元组的形式返回该月份第一天星期几，和该月的总天数。
# print(calendar.monthrange(2021,1))

# 拓展：
# calendar.Calendar(firstweekday=0)类
# 该类提供了许多生成器，如星期的生成器，某月日历生成器
#
# calendar.TextCalendar(firstweekday=0)类
# 该类提供了按月、按年生成日历字符串的方法
#
# calendar.HTMLCalendar(firstweekday=0)类
# 类似TextCalendar,不过生成器是HTML格式日历

# import datetime
# datetime.date.max

# from datetime import date
# datetime.date	表示日期，常用的属性有：year, month和day

# datetime.time	表示时间，常用属性有：hour, minute, second, microsecond

# datetime.datetime	表示日期时间

# datetime.timedelta	表示两个date、time、datetime实例之间的时间间隔，分辨率（最小单位）可达到微秒

# datetime.tzinfo	时区相关信息对象的抽象基类。它们由datetime和time类使用，以提供自定义时间的而调整。

# datetime.timezone	Python 3.2中新增的功能，实现tzinfo抽象基类的类，表示与UTC的固定偏移量
#
# from datetime import time
#
# atime = time(12,20,50)
# print(atime)
#
# ahour = atime.hour
# amin = atime.minute
# asec = atime.second
#
# print(f'时：{ahour}  分：{amin}  秒：{asec}')
#
# print(atime.isoformat())
#
# print(atime.strftime('%X'))
#
# print(atime.strftime('%H:%M:%S'))
#
# print(atime.strftime('%H/%M/%S'))

from datetime import datetime,date,time,timedelta
# 案例：
# 输出距离五一还有多少天？
# 输出30天后的日期


# 案例1
# current_day = date.today()
# print(f"{current_day}")
#
# target_today = date(current_day.year, 5, 1)
#
# if current_day > target_today:
#     target_today = date(current_day.year+1, 5, 1)
#     print(f"今年的五一已过，计算明年的五一：{target_today}")
#
# # 计算剩余天数
# remain_day = (target_today - current_day).days
#
# print(f"还剩下{remain_day}天")

# 案例2
# today = datetime.now()
# fulture_day = today + timedelta(days=30)
# print(f"30天后是：{fulture_day.strftime('%Y-%m-%d %X')}")

# custom_date = datetime(2026, 3, 3)
# future_from_custom = custom_date + timedelta(days=30)

# print(f"\n从2024年3月1日起，30天后是：{future_from_custom.strftime('%Y年%m月%d日')}")

# 方法3：只计算日期（不含时间）
# from datetime import date
# today_date = date.today()
# future_date_only = today_date + timedelta(days=30)
# print(f"\n30天后（仅日期）：{future_date_only}")