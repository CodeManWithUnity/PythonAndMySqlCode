import os
import sys
import calendar
import datetime
import time

# 1.输出当前目录下的所有文件及文件夹，将文件存入file_lt列表中输出，将文件夹存入dir_lt列表中输出
print(os.listdir())
file_lt = []
dir_lt = []
for itemdata in os.listdir():
    if os.path.isdir(itemdata):
        dir_lt.append(itemdata)
    elif os.path.isfile(itemdata):
        file_lt.append(itemdata)

print(f"{file_lt}\n{dir_lt}")


# 2.自定义异常类QukuanException
# 3.添加构造方法和打印方法
class QukuanException(Exception):

    def __init__(self,message):
        self.message = message
        super().__init__(self.message)

    def __str__(self):
        return self.message

# 4.定义一个函数，用来模拟从银行取钱，假设余额是3000元，手动输入取款金额，如果输入的数据大于余额，通过自定义异常，给出提示：您的余额不足

def BankMoney(remainMoney):
    try:
        qu_kuan_money = int(input("请输入要取款的金额"))
        if qu_kuan_money > remainMoney:
            raise QukuanException("您的余额不足")
    except QukuanException as e:
        print(e)



# 5.调用函数进行测试
# BankMoney(3000)

# 6.获取当前时间戳，并将时间戳转成时间组，再将时间组转成时间字符串，输出时间戳、时间组和时间字符串
timestamp = time.time()
print(timestamp)
time_array = time.localtime(timestamp)
print(time_array)
time_str = time.strftime("%Y-%m-%d %H:%M:%S",time_array)
print(time_str)
# 7.将时间字符串写入到文件time.txt中，再将“我正在参加月考”追加写入到time.txt文件

# with open("time.txt","w",encoding="utf-8") as time:
#     time.write(time_str)
#     with open("time.txt","a",encoding="utf-8") as tim:
#         time.write("我正在参加月考")

# 8.读取附件temper.txt中的信息，使用正则匹配到日期、最低气温和最高气温，将匹配出来的每条信息存入到字典中
import re
with open("temper.txt",'r',encoding="utf-8") as tem:
    temdatas = tem.readlines()
    tem_dic = {}
    for itemdata in temdatas:
        tem_date = re.search(r"日期[:|：](\d{4}-\d{2}-\d{2})", itemdata).group(1)
        tem_min = int(re.search(r"最低气温[:|：](\d+)", itemdata).group(1))
        tem_max = int(re.search(r"最高气温[:|：](\d+)", itemdata).group(1))
        tem_dic[tem_date] = [tem_min,tem_max]
    tem_list = []
    for item in tem_dic.items():
        tem_list.append(item)
    print(tem_list)


# 9.再将字典里的信息添加到一个列表里，最终将列表打印在控制台上
# 算法题：
# 1.给你一个字符串 jewels 代表石头中宝石的类型，另有一个字符串 stones 代表你拥有的石头。stones中每个字符代表了一种你拥有的石头的类型，你想知道你拥有的石头中有多少是宝石。字母区分大小写，因此 "a" 和 "A" 是不同类型的石头。
# 示例 1：
# 输入：jewels = "aA", stones = "aAAbbbb"
# 输出：3
# 示例 2：
# 输入：jewels = "z", stones = "ZZ"
# 输出：0
# 提示：
# 1 <= jewels.length, stones.length <= 50
# jewels 和 stones 仅由英文字母组成
# jewels 中的所有字符都是唯一的。
# 评分标准：
# a.自己分析时间复杂度（3分）
# b.结果正确（7分）