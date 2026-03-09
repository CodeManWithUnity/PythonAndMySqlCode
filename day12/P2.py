import os
import sys
import time
import calendar
# 1.获取info.txt文件的大小写入到xinxi.txt文件中
size = str(os.path.getsize("info.txt"))

with open("xinxi.txt","w",encoding="utf-8") as xinxi:
    xinxi.write(size)

# 2.将“欢迎您来八维人工智能学院学习，高薪就业”追加写入到文件xinxi.txt中

with open("xinxi.txt","a",encoding="utf-8") as xinxi:
    xinxi.write("欢迎您来八维人工智能学院学习，高薪就业")
    
# 3.自定义异常类ShortInputException
class ShortInputException(Exception):
    def __init__(self,length, atleast):
        self.length = length
        self.atleast = atleast

    def __str__(self):
        return f"输入的长度是{self.length}，长度至少应是{self.atleast}"


# 4.添加构造方法，有两个参数：length, atleast
# 5.添加打印方法，返回“输入的长度是XX，长度至少应是XX”
# 6.定义一个函数，用来判断输入的字符串长度，如果小于3则用raise语句来引发一个自定义的异常ShortInputException，否则输出：没有异常发生
def length_char(str):
    if len(str) < 3:
        raise ShortInputException(len(str),3)
    else:
        print(len(str))

# 7.调用函数进行测试

try:
    length_char("HelloWorld")
    length_char("Hi")
except ShortInputException as e:
    print(e)



# 8.获取当前时间组

print(time.localtime())


# 9.打印当前年历
calendar.prcal(time.localtime().tm_year)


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