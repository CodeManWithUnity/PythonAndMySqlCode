import datetime
import calendar
import os
import time
import re

# 一．文件操作、python内置模块
# （1）定义一个字符串变量date_str = "2024-08-20"，将其转换为datetime对象并输出
date_str = "2024-08-20"
date_array = datetime.datetime.strptime(date_str, "%Y-%m-%d")
print(date_array)

# （2）获取当前日期时间，分别输出年、月、日、时、分、秒
now = datetime.datetime.now()
print(f"{now.year}年{now.month}月{now.day}日{now.hour}时{now.minute}分{now.second}秒")

# （3）计算上面第1题的日期距离今天有多少天
julitoday = (now - date_array).days
print(f"距离今天{julitoday}天")

# （4）创建两个日期：date1 = datetime(2024, 1, 1)和
# date2 = datetime(2024, 12, 31)，计算它们相差多少天

date1 = datetime.datetime(2024, 1, 1)
date2 = datetime.datetime(2024, 12, 31)

xiangcha = (date2 - date1).days
print(f"相差{xiangcha}天")

# （5）获取当前时间的时间戳并输出
current_time = time.time()
print(current_time)

# （6）将当前日期格式化为"2024-03-15 14:30:25"的形式输出
now_date = datetime.datetime.now()
current_timeformat = datetime.datetime.strftime(now_date,"%Y-%m-%d %H:%M:%S")
print(current_timeformat)

# （7）打印输出当前日期的年历
calendar.prcal(datetime.datetime.now().year)


# （8）定义一个自定义异常类NegativeNumberError，类内不可以直接 pass

class NegativeNumberError(Exception):

    def __init__(self, msg):
        self.msg = msg
        super().__init__()

    def __str__(self):
        return self.msg


# （9）编写函数check_age(age)，如果年龄小于0或大于150，抛出自定义
# 异常NegativeNumberError （异常信息自己定义）

def check_age(age):
    try:
        if age < 0 or age > 150:
            raise NegativeNumberError("当前年龄不符合要求")
    except NegativeNumberError as e:
        print(e)


check_age(1000)


# （10）编写除法函数divide_numbers(a, b)，如果b等于0，抛出NegativeNumberError异常 异常信息为 ‘分母不能为0’

def divide_numbers(a, b):
    try:
        if b == 0:
            raise NegativeNumberError("分母不能为0")
    except NegativeNumberError as e:
        print(e)


divide_numbers(10, 0)


# （11）编写函数check_score(score)，如果分数不在0-100之间，抛出自定义异常NegativeNumberError（异常信息自己定义）

def check_score(score):
    try:
        if score < 0 or score > 100:
            raise NegativeNumberError("当前输入的分数不符合要求请重新输入")
    except NegativeNumberError as e:
        print(e)


check_score(140)


# （12）编写函数validate_length(text, min_len)，如果文本长度小于min_len，抛出自定义异常NegativeNumberError （异常信息自己定义）
def validate_length(text, min_len):
    try:
        if len(text) < min_len:
            raise NegativeNumberError("当前的文本长度不符合要求")
    except NegativeNumberError as e:
        print(e)


validate_length("helloworld", 1000)

# （13）编写一个函数，使用try...except捕获列表索引越界错误（IndexError）
nums_test = [1, 2, 3, 4, 5]


def set_listitem_value(nums, index, value):
    try:
        nums[index] = value
    except IndexError as e:
        print(e)


set_listitem_value(nums_test, 100, 39)

# （14）使用os模块获取当前工作目录并输出

print(os.getcwd())

# （15）在当前目录下创建一个名为test_folder的文件夹

os.makedirs("test_folder", exist_ok=True)

# （16）将test_folder重命名为my_folder

if os.path.exists("test_folder") and not os.path.exists("my_folder"):
    os.rename("test_folder", "my_folder")

# （17）列出当前目录下所有以.py结尾的文件

file_list = []

for item in os.listdir():
    if item.endswith(".py"):
        file_list.append(item)
print(file_list)

# （18）查看并输出操作系统的名称（Windows返回'nt'，Linux返回'posix'）

print(os.name)

# （19）删除上面创建的my_folder文件夹

if os.path.exists("my_folder"):
    os.removedirs("my_folder")

# （20）给定一个字符串：text = "姓名：王小明，电话：13812345678，邮箱：wangxm@163.com，生日：2005-05-20"
text = "姓名：王小明，电话：13812345678，邮箱：wangxm@163.com，生日：2005-05-20"
# （21）使用正则提取姓名（提示：姓名：([^，]+)）
name = re.search(r"姓名[:|：](\w+)", text)
print(name.group(1))

# （22）使用正则提取电话号码（11位数字）
tel = re.search(r"电话[:|：](\d{11})", text)
print(tel.group(1))
# （23）使用正则提取邮箱地址
ema = re.search(r"邮箱[:|：](\w+@\d+\.\w+)", text)
print(ema.group(1))
# （24）使用正则提取生日日期（格式：YYYY-MM-DD）
birth = re.search(r"生日[:|：](\d{4}-\d{2}-\d{2})", text)
print(birth.group(1))
# （25）使用正则验证字符串中是否包含"163.com"（返回True或False）
print(bool(re.search(r"163\.com", text)))
