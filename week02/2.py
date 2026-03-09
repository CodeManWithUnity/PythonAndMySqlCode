# import datetime,time,calendar
# import os
#
# # （1）定义一个字符串变量birthday_str = "2023-11-08"，将其转换为datetime对象并输出
# # birthday_str = "2023-11-08"
# # birthday_datetime = datetime.datetime.strptime(birthday_str, "%Y-%m-%d")
# # print(birthday_datetime)
#
#
# # （2）获取当前日期时间，分别输出年、月、日、时、分、秒
#
# # now_date= datetime.datetime.now()
# # print(f"{now_date.year}年{now_date.month}月{now_date.day}日{now_date.hour}时{now_date.minute}分{now_date.second}秒")
#
# # （3）计算上面第1题的日期距离今天有多少天
# #
# # birthday_str = "2023-11-08"
# # birthday_datetime = datetime.datetime.strptime(birthday_str, "%Y-%m-%d")
# # now_date = datetime.datetime.today()
# # days = (now_date - birthday_datetime).days
# # print(days)
#
# # （4）创建两个日期：first_day = datetime(2023, 2, 1)和last_day = datetime(2023, 8, 31)，计算它们相差多少天
#
# # first_day = datetime.datetime(2023, 2, 1)
# # last_day = datetime.datetime(2023, 8, 31)
# #
# # days = (last_day - first_day).days
# # print(days)
#
#
# # （5）输出当前时间的时间戳
# # now = datetime.datetime.now()
# # print(now.timestamp())
# # print(time.time())
#
#
# # （6）将当前日期格式化为"2023-05-18 10:20:15"的形式输出
#
# # now = datetime.datetime.now()
# # now_date = datetime.datetime.strftime(now,"%Y-%m-%d %H:%M:%S")
# #
# # print(now_date)
#
#
#
# # （7）打印输出当前日期的年历
# # now = datetime.datetime.now()
# # print(calendar.prcal(now.year))
#
#
# # （8）定义一个自定义异常类DataError，类内不可以直接 pass
#
# # class DataError(Exception):
# #
# #     def __init__(self,msg):
# #         self.msg = msg
# #         super().__init__(msg)
# #
# #     def __str__(self):
# #         return self.msg
#
#
#
# # （9）编写函数validate_weight(weight)，如果体重小于0或大于500，抛出自定义异常DataError （异常信息自己定义）
#
#
# # def validate_weight(weight):
# #     if weight < 0 or weight > 500:
# #         raise  DataError("当前的数据错误")
# #
# # try:
# #     validate_weight(520)
# # except DataError as e:
# #     print(e)
#
# # （10）编写除法函数compute_ratio(m, n)，如果n等于0，抛出DataError异常 异常信息为 '除数不可为0'
#
# # def compute_ratio(m, n):
# #     if n == 0:
# #         raise DataError("除数不可为0")
# #
# # try:
# #     compute_ratio(10,0)
# # except DataError as e:
# #     print(e)
#
# # （11）编写函数validate_percentage(percentage)，如果百分比不在0-100之间，抛出自定义异常DataError（异常信息自己定义）
#
# # def validate_percentage(percentage):
# #     if percentage < 0 or percentage > 100:
# #         raise DataError("百分比要在0-100之间")
# #
# # try:
# #     validate_percentage(101)
# # except DataError as e:
# #     print(e)
#
# # （12）编写函数verify_string_length(string, min_size)，如果文本长度小于min_size，抛出自定义异常DataError （异常信息自己定义）
# #
# # def verify_string_length(string, min_size):
# #     if len(string) < min_size:
# #         raise DataError(f"文本长度应该大于{min_size}")
# # try:
# #     verify_string_length("HelloWorld", 1000)
# # except DataError as e:
# #     print(e)
#
# # （13）编写一个函数，使用try...except捕获列表索引越界错误（IndexError）
#
# # def set_listitem_value(nums,index,value):
# #     try:
# #         nums[index] = value
# #     except IndexError as e:
# #         print(e)
# #
# #
# #
# # nums = [1, 2, 3, 4, 5]
# # set_listitem_value(nums, 10, 29)
#
#
# # （14）使用os模块输出当前工作目录
# # print(os.getcwd())
#
# # （15）在当前目录下创建一个名为temp_dir的文件夹
#
# # os.makedirs("temp_dir",exist_ok=True)
#
# # （16）将temp_dir重命名为backup_dir
# # if os.path.exists("temp_dir"):
# #     os.rename("temp_dir","backup_dir")
#
# # （17）列出当前目录下所有以.py结尾的文件
#
# # file_list = []
# # for item in os.listdir():
# #     if item.endswith(".py"):
# #         file_list.append(item)
# #
# # print(file_list)
#
# # （18）输出操作系统的名称（Windows返回'nt'，Linux返回'posix'）
# # print(os.name)
#
#
# # （19）删除上面创建的backup_dir文件夹
# # if os.path.exists("backup_dir"):
# #     os.removedirs("backup_dir")
#
# # （20）给定一个字符串：user_info = "姓名：张伟，电话：13698745632，邮箱：zhangwei@gmail.com，生日：2004-12-25"
# user_info = "姓名：张伟，电话：13698745632，邮箱：zhangwei@gmail.com，生日：2004-12-25"
#
# import re
# # （21）使用正则提取姓名（提示：姓名：([^，]+)）
#
# name = re.search(r"姓名：(\w+)",user_info)
# print(name.group(1))
#
#
#
# # （22）使用正则提取电话（11位数字）
#
# tel = re.search(r"电话：(\d{11})",user_info)
# print(tel.group(1))
#
#
# # （23）使用正则提取邮箱
# ema = re.search(r"邮箱：(\w+@\w+\.\w+)",user_info)
# print(ema.group(1))
#
# # （24）使用正则提取生日（格式：YYYY-MM-DD）
#
# birth = re.search(r"生日：(\d{4}-\d{2}-\d{2})", user_info)
# print(birth.group(1))
#
# # （25）使用正则验证字符串中是否包含"gmail.com"（返回True或False）
#
# print(bool(re.search(r"gmail\.com",user_info)))