import os,sys
# 1.获取当前工作目录
# print(os.getcwd())
# 2.在当前目录下创建一个aa目录下有bb目录下有cc目录（aa/bb/cc），支持多次运行不报错
# os.makedirs("aa/bb/cc", exist_ok=True)
# 3.删除aa/bb/cc目录
# if os.path.exists("aa/bb/cc"):
#     os.removedirs("aa/bb/cc",)
# 4.输出当前目录下的所有文件及文件夹
# file_list = os.listdir()
# for item in file_list:
# print(item)

# 5.将当前目录下的所有文件保存到file_lt列表中并输出
# file_list = os.listdir()
# file_lt = []
#
# for item in file_list:
#     if os.path.isfile(item):
#         file_lt.append(item)
# for item in file_lt:
#     print(item)


# 6.将当前目录下的所有文件夹保存到dir_lt列表中并输出
# file_list = os.listdir()
# dir_lt = []
#
# for item in file_list:
#     if os.path.isdir(item):
#         dir_lt.append(item)
# for item in dir_lt:
#     print(item)
# 7.在当前目录下创建文件wj.txt，并写入“人工智能学院”
# with open("wj.txt","w", encoding="utf-8") as wj:
#     wj.write("人工智能学院")


# 8.将wj.txt重新命名为rgzn.txt

# if os.path.exists("wj.txt"):
#     os.rename("wj.txt", "rgzn.txt")

# 9.删除文件rgzn.txt
# if os.path.exists("rgzn.txt"):
#     os.remove("rgzn.txt")
#

# 算法题：
# 1.速算机器人。小扣在秋日市集发现了一款速算机器人，店家对机器人说出两个数字（记作 x 和 y），请小扣说出计算指令：
# "A" 运算：使 x = 2 * x + y；
# "B" 运算：使 y = 2 * y + x。
# 在本次游戏中，店家说出的数字为 x = 1 和 y = 0，小扣说出的计算指令记作仅由大写字母 A、B 组成的字符串s，字符串中字符的顺序表示计算顺序，请返回最终x与y的和为多少。
# 示例1：
# 输入：s = "AB"
# 输出：4
# 解释：经过一次A运算后，x = 2, y = 0，再经过一次B运算，x = 2, y = 2。最终x与y之和为 4。
# 评分标准：
# a.自己分析时间复杂度（3分）

# b.结果正确（7分）