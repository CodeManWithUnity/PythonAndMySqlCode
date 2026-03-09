# (1)	创建手机类Phone，类属性 brand_type = '智能手机'（2分）
# (2)	使用构造方法构造以下几个属性：model（型号）,price（价格）,brand（品牌），其中价格设置为私有属性
# (3)	创建打印魔法方法，返回对象的基本信息如下：xx型号是xx品牌推出的一款xx类型（类属性）的手机，售价xx元
# (4)	创建析构方法，打印输出：手机用旧了，换一台吧
# (5)	创建实例方法get_price，返回手机价格
# (6)	创建实例方法change_price，手机价格减少50
# (7)	创建实例方法change_brand，参数n用于修改所属品牌
# (8)	创建对象p1 = Phone('Mate60', 6000, '华为')
# (9)	先打印对象，随后调用3次change_price方法，再次打印对象
# (10)	调用get_price以显示手机价格
# (11)	创建子类Phone2，继承自Phone类
# (12)	重写父类的get_price方法，输出：该手机已停产，无法查询价格
# (13)	创建子类对象p2，属性分别为'iPhone6', 0, '苹果'
# (14)	调用change_brand，将品牌修改为'富士康代工'
# (15)	打印对象，查看是否修改成功，最后调用get_price方法

# class Phone(object):
#     brand_type = '智能手机'
#
#     def __init__(self, model, price, brand):
#         self.model = model
#         self._price = price
#         self.brand = brand
#
#     def __str__(self):
#         return f"{self.model}型号是{self.brand}品牌推出的一款{self.brand_type}类型的手机，售价{self._price}元"
#
#     def __del__(self):
#         print("手机用旧了，换一台吧")
#
#     def get_price(self):
#         return self._price
#
#     def change_price(self):
#         self._price -= 50
#
#     def change_brand(self, n):
#         self.brand = n
#
#
# p1 = Phone("Mate60", 6000, '华为')
# print(p1)
#
# for i in  range(3):
#     p1.change_price()
#
# print(p1)
#
# jiage = p1.get_price(p1)
# print(jiage)
#
#
# class Phone2(Phone):
#     def get_price(self):
#         print("该手机已停产,无法查询价格")
#
#
# p2 = Phone2("iPhone6", 0, "苹果")
# p2.change_brand("富士康代工")
#
#
# print(p2)
#
#
# p2_price = p2.get_price()
#
# # 一．文件操作（25分）
# # （一）文件的读取和写入 （每题5分，共25分）
# # 1借助 with open 语句打开当前目录下的 readme.txt，将文件中的全部文字读取出来并显示在屏幕上。
#
# with open("readme.txt",'r') as ra:
#     print(ra.read())
#
# # 2利用 with open 在当前目录新建一个 save.txt 文件，将字符串 "Hello Python" 写入其中。
# with open("save.txt", "w", encoding="utf-8") as sv:
#     sv.write("Hello Python")
#
# # 3通过 with open 以追加模式打开 history.txt，在文件末尾另起一行写入 "2025-11-20"。
# with open("history.txt",'a+', encoding='utf-8') as hist:
#     hist.write("2025-11-20")
#
#
# # 4用 with open 打开 sample.txt，取出文件开头的10个字符并将其打印出来。
# with open("sample.txt", 'r+', encoding = "utf-8") as sm:
#     print(sm.read(10))
#
# # 5分别以二进制只读和二进制只写模式用 with open 打开 cover.jpg 和 cover_copy.jpg，将 cover.jpg 的全部内容复制到 cover_copy.jpg 中。
# with open ("cover.png",'rb',encoding="utf-8") as cv:
#     file_data = cv.read()
#     with open("cover_copy.png", 'wb', encoding = "utf-8") as cvc:
#         cvc.write(file_data)