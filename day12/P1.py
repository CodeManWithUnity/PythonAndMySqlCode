# 1.获取xinwen.txt文件的大小和这个文件路径信息都写入到aa.txt文件中
# import os,sys
# size = str(os.path.getsize("xinwen.txt"))
# cwd = os.path.abspath("xinwen.txt")
# with open("aa.txt","w",encoding="utf-8") as aa:
#     aa.write(f"{size}\n")
#     aa.write(cwd)
# 2.异常处理，封装到函数里。自定义异常类StringLengthError
import datetime
import time
import re


class StringLengthError(Exception):

    def __init__(self, message):
        self.message = message
        super().__init__(self.message)

    def __str__(self):
        return self.message


# 3.手动创建bb.txt文件，写入内容
# with open("bb.txt","w",encoding="utf-8") as bb:
#         bb.write("Hello World")


# 4.如果读出来的内容长度小于10，抛出异常。并在合适位置捕获异常，如果长度大于等于10则正常打印长度

# with open("aa.txt","r",encoding="utf-8") as aa:
#     try:
#         strLength = len(aa.read())
#         if strLength < 10:
#             raise StringLengthError("内容长度小于10")
#         else:
#             print(strLength)
#     except StringLengthError as e:
#         print(e)
# 5.在入口中进行测试

# def check_file_content_length(file_path):
#     try:
#         # 读取文件内容
#         with open(file_path, 'r', encoding='utf-8') as f:
#             content = f.read().strip()  # strip()去除首尾空白，避免空行干扰长度判断
#             length = len(content)
#             if length < 10:
#                 raise StringLengthError(f"内容长度{length} < 10，不符合要求")
#             print(f"内容长度符合要求，长度为：{length}")
#     except StringLengthError as e:
#         print(f"捕获异常：{e}")
#     except FileNotFoundError:
#         print(f"错误：文件{file_path}不存在，请先手动创建")
#
# if __name__ == "__main__":
#     # 手动创建bb.txt文件后，修改此处的文件路径（若文件不在当前目录，需写绝对路径）
#     file_path = "bb.txt"
#     check_file_content_length(file_path)

# 6.获取当前时间戳并将其转化为时间组和时间字符串

timestamp = time.time()

time_array = time.localtime(timestamp)
print(time_array)

time_str = time.strftime("%Y-%m-%d %H:%M:%S", time_array)
print(time_str)

# 7.获取当前月份

print(datetime.datetime.today().month)

# 8.读取附件huawei.txt中的手机信息，通过正则获取品牌和价格，并且品牌作为key,价格作为value存入字典并打印（注意txt文件中有2组数据）

with open("huawei.txt", 'r', encoding="utf-8") as huawei:
    datas = huawei.readlines()
    for data_line in datas:
        brand = re.search(r"品牌[：|:](\w+)", data_line)
        print(brand.group(1))
    for data_line in datas:
        price = re.search("价格[：|:](\d{2,})", data_line)
        print(price.group(1))


# 9.在文件中追加一组数据：品牌：iphone15，重量：171g，尺寸6.1英寸，分辨率：2556*1179,操作系统：ios,价格：5999
# str = "品牌：iphone15，重量：171g，尺寸6.1英寸，分辨率：2556*1179,操作系统：ios,价格：5999"
# with open("huawei.txt","a",encoding="utf-8") as huawei:
#     huawei.write(str)

# 算法题：
# 1.给你一个字符串 jewels 代表石头中宝石的类型，另有一个字符串 stones 代表你拥有的石头。stones中每个
# 字符代表了一种你拥有的石头的类型，你想知道你拥有的石头中有多少是宝石。字母区分大小写，因此 "a" 和 "A" 是不同类型的石头。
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
class LengthError(Exception):
    def __init__(self, message):
        self.message = message
        super().__init__(self.message)

    def __str__(self):
        return self.message


jewels = "z"
stones = "ZZ"


def jewels_num(jewels, stones):
    num = 0
    try:
        if len(jewels) < 1 or len(stones) > 50:
            raise LengthError("字符长度不对，请输入正确的石头和宝石类型")
        else:
            for char in stones:
                if char in jewels:
                    num += 1
    except LengthError as e:
        print(e)

    return num


print(f"宝石的个数是{jewels_num(jewels,stones)}个")