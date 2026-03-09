import calendar
import datetime
import os
import time

# （1）定义一个字符串变量time_string = "2025-06-15"，将其转换为datetime对象并输出
time_string = "2025-06-15"
time_obj = datetime.datetime.strptime(time_string, "%Y-%m-%d")
print(time_obj)

# （2）获取当前日期时间，分别输出年、月、日、时、分、秒
now_date = datetime.datetime.now()
print(f"{now_date.year}年{now_date.month}月{now_date.day}日{now_date.hour}时{now_date.minute}分{now_date.second}秒")


# （3）计算上面第1题的日期距离今天有多少天

days = (now_date - time_obj).days
print(days)

# （4）创建两个日期：start_date = datetime(2025, 3, 1)和end_date = datetime(2025, 9, 30)，计算它们相差多少天

start_date = datetime.datetime(2025, 3, 1)
end_date = datetime.datetime(2025, 9, 30)

cha_zhi = (end_date - start_date).days
print(cha_zhi)


# （5）获取当前时间的时间戳并输出

print(time.time())


# （6）将当前日期格式化为"2025-07-20 16:45:30"的形式输出

now_riqi = datetime.datetime.now()
now_riqi_format = datetime.datetime.strftime(now_riqi,"%Y-%m-%d %H:%M:%S")
print(now_riqi_format)

# （7）打印输出当前日期的年历
current_riqi = datetime.date.today()

calendar.prcal(current_riqi.year)


# （8）定义一个自定义异常类InvalidValueError，类内不可以直接 pass

class InvalidValueError(Exception):

    def __init__(self,message):
        self.message = message
        super().__init__(Exception)

    def __str__(self):
        return self.message

# （9）编写函数verify_height(height)，如果身高小于0或大于300，抛出自定义异常InvalidValueError （异常信息自己定义）


def verify_height(height):

    if height < 0 or height > 300:
        raise InvalidValueError("身高应该是一个在0-300之间的数字")

try:
    verify_height(320)

except InvalidValueError as e:
    print(e)


# （10）编写除法函数calculate_division(x, y)，如果y等于0，抛出InvalidValueError异常 异常信息为 ‘除数不能为0’

def calculate_division(x, y):
    if y == 0:
        raise InvalidValueError("除数不能为0")

try:
    calculate_division(10,0)
except InvalidValueError as e:
    print(e)


# （11）编写函数verify_grade(grade)，如果成绩不在0-100之间，抛出自定义异常InvalidValueError（异常信息自己定义）

def verify_grade(grade):
    if grade < 0 or grade > 100:
        raise InvalidValueError("当前的数字不合法")


try:
    verify_grade(120)
except InvalidValueError as e:
    print(e)



# （12）编写函数check_text_length(content, minimum_length)，如果文本长度小于minimum_length，抛出
# 自定义异常InvalidValueError （异常信息自己定义）


def check_text_length(content, minimum_length):
    if len(content) < minimum_length:
        raise InvalidValueError(f"文本的长度应该大于{minimum_length}")

try:
    check_text_length("Hello,World", 1000)
except InvalidValueError as e:
    print(e)


# （13）编写一个函数，使用try...except捕获列表索引越界错误（IndexError）

num_list = [1, 2, 3, 4, 5]

def set_listitem_value(nums,index,value):
    try:
        nums[index] = value
    except IndexError as e:
        print(e)

set_listitem_value(num_list,10,0)


# （14）使用os模块输出当前工作目录

print(os.getcwd())

# （15）在当前目录下创建一个名为data_folder的文件夹

os.makedirs("data_folder", exist_ok=True)


# （16）将data_folder重命名为project_folder

if os.path.exists("data_folder") and not os.path.exists("project_folder") :

    os.rename("data_folder", "project_folder")

# （17）列出当前目录下所有以.py结尾的文件
file_list = []
for item in os.listdir():
    if item.endswith(".py"):
        file_list.append(item)
print(file_list)

# （18）输出操作系统的名称（Windows返回'nt'，Linux返回'posix'）

print(os.name)


# （19）删除上面创建的project_folder文件夹

if os.path.exists("project_folder"):
    os.removedirs("project_folder")


# （20）给定一个字符串：info = "姓名：李华，电话：13987654321，邮箱：lihua@qq.com，生日：2003-09-15"
info = "姓名：李华，电话：13987654321，邮箱：lihua@qq.com，生日：2003-09-15"
import re
# （21）使用正则提取姓名（提示：姓名：([^，]+)）

name = re.search(r"姓名：(\w+)",info)
print(name.group(1))

# （22）使用正则提取电话（11位数字）
tel = re.search(r"电话：(\d{11})",info)
print(tel.group(1))

# （23）使用正则提取邮箱
ema = re.search(r"邮箱：(\w+@\w+\.\w+)",info)
print(ema.group(1))

# （24）使用正则提取生日（格式：YYYY-MM-DD）
birth = re.search(r"生日：(\d{4}-\d{2}-\d{2})",info)
print(birth.group(1))


# （25）使用正则验证字符串中是否包含"qq.com"（返回True或False）

print(bool(re.search(r"qq\.com",info)))

