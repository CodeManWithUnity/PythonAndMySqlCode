import os, sys

# 1.使用os模块判断“my_file1/my_file2/my_file3”目录是否存在，若存在则提示“该目录已存在”，若不存在则创建


if os.path.exists("my_file1/my_file2/my_file3"):
    print("该目录已存在")
else:
    os.makedirs("my_file1/my_file2/my_file3")

# 2.使用os模块打印当前的工作目录

print(os.getcwd())

# 3.列出当前工作目录中的所有文件和文件夹，写入到文件fd.txt中

file_list = os.listdir()
with open("fd.txt", "w", encoding="utf-8") as fd:
    for item in file_list:
        fd.write(f"{item}\n")

# 4.获取附件info.txt文件的大小并打印到终端

print(os.path.getsize("info.txt"))

# 5.将附件info.txt文件名修改为day10.txt
if os.path.exists("info.txt"):
    os.rename("info.txt", "day10.txt")

# 6.删除day10.txt文件
#
if os.path.exists("day10.txt"):
    os.remove("day10.txt")

# 7.获取python解释程序的版本信息

print(sys.version)

# 8.创建多层文件夹d1/d2/d3，支持重复运行不报错

os.makedirs("d1/d2/d3", exist_ok=True)

# 9.删除多层文件夹d1/d2/d3

if os.path.exists("d1/d2/d3"):
    os.removedirs("d1/d2/d3")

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

zhi_ling = input("请输入仅由大写字母 A、B 组成的字符串s：")


def calculate_robot(zhiling):
    x = 1
    y = 0
    for char in zhiling:
        if char == "A":
            x = 2 * x + y
        elif char == "B":
            y = 2 * y + x

    return x + y


print(calculate_robot(zhi_ling))

# 时间复杂度是：O(n)


# 1.给定一个整数列表 nums ，如果列表中存在重复元素，返回 True ；如果列表中每个元素都不相同，返回 False 。例如，nums = [1,2,3,1]，返回 True；nums = [1,2,3,4]，返回 False。
# 评分标准：
# a.自己分析时间复杂度（2分）
# b.结果正确（3分）

nums = [1, 2, 3, 1]


def is_chongfu(nums):
    nums_list = nums
    nums_set = set(nums_list)
    if len(nums_list) == len(nums_set):
        return False
    else:
        return True


print(is_chongfu(nums))

# 时间复杂度是 O(n)(主要在list->set这一步)
