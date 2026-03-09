# (1)	创建游戏类Game，类属性 s = ‘FPS’（2分）
# (2)	使用构造方法构造以下几个属性：name（游戏名）,price（游戏价格）,company（所属公司）,其中价格设置为私有属性
# (3)	创建打印魔法方法，返回对象的基本信息如下：xx游戏是xx公司推出的一款xx类型（类属性）的游戏，售价xx元
# (4)	创建析构方法，打印输出：游戏不好玩，卸载了吧
# (5)	创建实例方法get_price,返回游戏价格
# (6)	创建实例方法change_price，游戏价格减少20
# (7)	创建实例方法change_company，参数n用于修改所属公司
# (8)	创建对象CF = Game(‘穿越火线’,100,’腾讯’)
# (9)	先打印对象，随后调用5次change_price方法，再次打印对象
# (10)	调用get_price以显示游戏价格
# (11)	创建子类Game2,继承自Game类
# (12)	重写父类的get_price方法，输出：游戏早就不收费啦
# (13)	创建子类对象PUBG，属性分别为’绝地求生’,0,’拳头’
# (14)	调用change_company，将公司修改为’蓝洞’
# (15)	打印对象，查看是否修改成功，最后调用get_price方法


# class Game(object):
#     s = 'FPS'
#
#     def __init__(self, name, price, company):
#         self.name = name
#         self.price = price
#         self.__company = company
#
#     def __str__(self):
#         return f"{self.name}游戏是{self.__company}公司推出的一款{self.s}类型的游戏.售价{self.price}元"
#
#     def __del__(self):
#         print("游戏不好玩，卸载了吧")
#
#     def get_price(self):
#         return self.price
#
#     def change_price(self):
#         self.price -= 20
#         return self.price
#
#     def change_company(self, n):
#         self.__company = n
#
#
# CF = Game('穿越火线', 100, '腾讯')
# print(CF)
#
# for i in range(5):
#     CF.change_price()
#
# CF_price = CF.get_price()
# print("CF的价格是", CF_price)
#
#
# class Game2 (Game):
#
#     def get_price(self):
#         print("游戏早就不收费了")
#
#
# PUBG = Game2('绝地求生', 0, '拳头')
# PUBG.change_company('蓝洞')
# print("修改后的游戏信息", PUBG)
#
#
# p_price = PUBG.get_price()
# print(p_price)
#
# del CF
# del PUBG


# sr = my_game.__str__()
# print(sr)

# 一．文件操作（25分）
# （一）文件的读取和写入 （每题5分，共25分）
# 1借助 with open 语句，将当前目录中的 notes.txt 文件打开，把其中所有文字内容输出到屏幕上。
# with open('notes.txt', 'r') as file:
#     print(file.read())

# 2利用 with open 新建一个叫 output.txt 的文件，把字符串 "Python is fun" 存入该文件。
# with open('output.txt', 'w+', encoding='utf-8') as file_data:
# file_data.write("Python is fun")


# 3通过 with open 以追加方式打开 record.txt，在已有内容末尾新增一行 "2025-06-01"。

# with open('record.txt', 'a+',encoding='utf-8') as ad:
#     ad.write("2025-06-01")

# 4用 with open 打开 info.txt，从文件开头截取3个字符并将其显示出来。
# with open('info.txt','r+') as ifo:
#     print(ifo.read())
#     ifo.seek(3,0)
#     ifo.truncate(3)
#     ifo.close()
# ifo1 = open('info.txt')
# print(ifo1.read())
# 5分别用 with open 以二进制方式打开 photo.jpg（只读）和 photo_copy.jpg（只写），把 photo.jpg 的全部数据写入 photo_copy.jpg 中。
# with open("photo.jpg", 'rb') as source_file:
#
#     image_data = source_file.read()
#     print(f"成功读取photo.jpg，文件大小为：{len(image_data)}字节")
#
#     with open("photo_copy.jpg",'wb') as target_file:
#         target_file.write(image_data)