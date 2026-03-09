# import os,sys
# # 1.获取当前工作目录
# # print(os.getcwd())
#
# # 2.获取Python解释器的版本信息
# # print(sys.version)
#
# # 3.使用os模块创建一个名为“my_folder”的文件夹
# os.makedirs("my_folder",exist_ok=True)
#
# # 4.在上题的文件夹中创建一个名为“my_file.txt”的文本文件，并写入自己的名字
#
# # os.chdir("./my_folder")
#
# # with open('my_file.txt','w') as mf:
# #     mf.write("liutao")
#
# # 5.获取“my_file.txt”文件的绝对路径
# # ads_path = os.path.abspath("my_folder/my_file.txt")
# # print(ads_path)
#
# # 6.获取“my_file.txt”文件的大小
# # file_size = os.path.getsize("my_file.txt")
# # print(file_size)
# # 7.获取当前工作目录中所有文件和文件夹
# # dir_list = os.listdir()
# # for item in dir_list:
# #     print(item)
#
# # 8.创建一个空目录dir
# # os.makedirs("dir",exist_ok=True)
#
# # 9.删除空目录dir
# #
# # if os.path.exists("dir"):
# #     os.rmdir("dir")
# # 算法题：
# # 1.速算机器人。小扣在秋日市集发现了一款速算机器人，店家对机器人说出两个数字（记作 x 和 y），请小扣说出计算指令：
# # "A" 运算：使 x = 2 * x + y；
# # "B" 运算：使 y = 2 * y + x。
# # 在本次游戏中，店家说出的数字为 x = 1 和 y = 0，小扣说出的计算指令记作仅由大写字母 A、B 组成的字符串s，字符串中字符的顺序表示计算顺序，请返回最终x与y的和为多少。
# # 示例1：
# # 输入：s = "AB"
# # 输出：4
# # 解释：经过一次A运算后，x = 2, y = 0，再经过一次B运算，x = 2, y = 2。最终x与y之和为 4。
# # 评分标准：
# # a.自己分析时间复杂度（3分）
#
#
# # def calculate_robot(x, y, zhiling):
# #     for char in zhiling:
# #         if char == "A":
# #             x = 2 * x + y
# #         elif char == "B":
# #             y = 2 * y + x
# #     return x + y
# #
# #
# # zhi_ling = input("请输入计算仅由大写字母 A、B 组成的字符串指令：")
# # print(calculate_robot(1, 0, zhi_ling))
#
#
#
#
# # b.结果正确（7分）