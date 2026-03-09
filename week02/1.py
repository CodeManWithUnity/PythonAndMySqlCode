import datetime, time, calendar
import os
import sys


# （1）定义一个字符串变量time_string = "2025-06-15"，将其转换为datetime对象并输出
# time_string = "2025-06-15"
# timeobj = datetime.datetime.strptime(time_string,"%Y-%m-%d")
# print(timeobj.date())


# （2）获取当前日期时间，分别输出年、月、日、时、分、秒

# current_day = datetime.datetime.today()
# print(f"{current_day.year}年{current_day.month}月{current_day.day}日")


# （3）计算上面第1题的日期距离今天有多少天
# time_string = "2025-06-15"
# timeobj = datetime.datetime.strptime(time_string,"%Y-%m-%d")
# current_day = datetime.datetime.today()
#
# days = (current_day - timeobj).days
# print(days)

# （4）创建两个日期：start_date = datetime(2025, 3, 1)和end_date = datetime(2025, 9, 30)，计算它们相差多少天

# start_date = datetime.datetime(2025, 3, 1)
# end_date = datetime.datetime(2025, 9, 30)
# days = (end_date - start_date).days
# print(days)

# （5）获取当前时间的时间戳并输出
# print(time.time())


# （6）将当前日期格式化为"2025-07-20 16:45:30"的形式输出
# 获取当前日期时间
# now = datetime.datetime.now()
#
# # 格式化为 "2025-07-20 16:45:30" 形式
# formatted = now.strftime("%Y-%m-%d %H:%M:%S")
#
# print(formatted)
# （7）打印输出当前日期的年历
# now = datetime.datetime.now()
# calendar.prcal(now.year)

# （8）定义一个自定义异常类InvalidValueError，类内不可以直接 pass


# （9）编写函数verify_height(height)，如果身高小于0或大于300，抛出自定义异常InvalidValueError （异常信息自己定义）

# 
# class InvalidValueError(Exception):
#     def __init__(self, message):
#         self.message = message
#         super().__init__(message)
# 
#     def __str__(self):
#         return f"{self.message}"

# #
# def verify_height(height):
#     if height < 0 or height > 300:
#         raise InvalidValueError("身高需要在0到300之间请重新输入")
#     return True
#
#
# try:
#     verify_height(-10)
# except InvalidValueError as e:
#     print(e)

# （10）编写除法函数calculate_division(x, y)，如果y等于0，抛出InvalidValueError异常 异常信息为 ‘除数不能为0’


# def calculate_division(x, y):
#     if y == 0:
#         raise InvalidValueError("除数不能为0")
#
# try:
#     calculate_division(1,0)
# except InvalidValueError as e:
#     print(e)

# （11）编写函数verify_grade(grade)，如果成绩不在0-100之间，抛出自定义异常InvalidValueError（异常信息自己定义）

# def verify_grade(grade):
#     if grade < 0 or grade > 100:
#         raise InvalidValueError("成绩要在0-100之间")
#
# try:
#     verify_grade(102)
# except InvalidValueError as e:
#     print(e)
# （12）编写函数check_text_length(content, minimum_length)，如果文本长度小于minimum_length，抛出自定义异常InvalidValueError （异常信息自己定义）

# def check_text_length(content, minimum_length):
#     if len(content) < minimum_length:
#         raise InvalidValueError(f"文本长度应该大于{minimum_length}")
#
# try:
#     check_text_length("HelloWorld",1000)
# except InvalidValueError as e:
#     print(e)

# （13）编写一个函数，使用try...except捕获列表索引越界错误（IndexError）

# def set_listitem_value(num_list,index,num):
#     try:
#         num_list[index] = num
#     except IndexError as e:
#         print(e)
#
#
# num_list = [1, 2, 3, 4]
#
# set_listitem_value(num_list,6,10)
#

# （14）使用os模块输出当前工作目录

# print(os.getcwd())

# （15）在当前目录下创建一个名为data_folder的文件夹

# os.makedirs("data_folder",exist_ok = True)

# （16）将data_folder重命名为project_folder

# os.rename("data_folder","project_folder")


# （17）列出当前目录下所有以.py结尾的文件

# file_list = []
# for item in os.listdir():
#     if item.endswith(".py"):
#         file_list.append(item)
#
# print(file_list)
# （18）输出操作系统的名称（Windows返回'nt'，Linux返回'posix'）

# print(sys.platform)
# print(os.name)

# （19）删除上面创建的project_folder文件夹

# if os.path.exists("project_folder"):
#     os.removedirs("project_folder")


# （20）给定一个字符串：info = "姓名：李华，电话：13987654321，邮箱：lihua@qq.com，生日：2003-09-15"

# info = "姓名：李华，电话：13987654321，邮箱：lihua@qq.com，生日：2003-09-15"

# import re
# （21）使用正则提取姓名（提示：姓名：([^，]+)）

# name = re.search(r"姓名：(\w+)", info)
# print(name.group(1))


# （22）使用正则提取电话（11位数字）
# tel = re.search(r"电话：(\d{11})",info)
# print(tel.group(1))

# （23）使用正则提取邮箱
# ema = re.search(r"邮箱：(\w+@\w+\.\w+)",info)
# print(ema.group(1))
# （24）使用正则提取生日（格式：YYYY-MM-DD）

# birth = re.search(r"生日：(\d{4}-\d{2}-\d{2})",info)
# print(birth.group(1))


# （25）使用正则验证字符串中是否包含"qq.com"（返回True或False）
# has_qq_com = bool(re.search(r"qq\.com", info))
# print(has_qq_com)