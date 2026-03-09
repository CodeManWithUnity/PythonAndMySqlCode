# (1)创建一个基类Person,类属性 leg=2
# (2)构造几个对象属性：name,age,score，分别表示名字、年龄和成绩，并对他们进行初始化
# (3)创建打印方法，返回对象基本信息：我叫xx，今年xx岁了，期末考了xx分
# (4)创建析构方法，打印输出：’辞旧迎新，把去年的所有不好都忘记！’
# (5)创建实例方法，get_money，函数内判断：如果分数大于等于90分，输出：今年考的不错，可以收压岁钱啦！否则输出：没考好，不好意思收压岁钱
# (6)创建子类Student1，继承自Person类
# (7)重写父类的get_money方法，函数内输出：有钱没钱，回家过年！
# (8)创建子类Student1的对象xiaoming，名字小明，年龄12，成绩66
# (9)打印xiaoming对象，观察结果，并调用get_money方法
# (10)创建子类Student2，继承自Person类
# (11)重写父类的get_money方法，将判断分数线改为80分，其余功能不变
# (12)创建实例方法change_score，参数n用于修改成绩
# (13)创建子类Student2的对象xiaobai，名字小白,年龄17，成绩78
# (14)打印xiaobai对象，并调用get_money方法，查看是否能拿到压岁钱
# (15)调用change_score方法，将成绩修改为98，再次调用get_money方法，查看是否能拿到压岁钱

# class Person(object):
#     leg = 2
#
#     def __init__(self, name, age, score):
#         self.name = name
#         self.age = int(age)
#         self.score = int(score)
#
#     def __str__(self):
#
#         return f"我叫'{self.name}',今年'{self.age}'岁了，期末考了'{self.score}'分"
#
#     def __del__(self):
#         print("辞旧迎新，把去年的所有不好都忘记！")
#
#     def get_money(self):
#         if self.score > 90:
#             print("今年考的不错，可以收压岁钱啦！")
#         else:
#             print("没考好，不好意思收压岁钱")
#         return self.score
#
#
# class Student1(Person):
#
#     def get_money(self):
#         print("有钱没钱，回家过年！")
#         return self.score
#
#
# xiaoming = Student1("小明", 12, 66)
# print(xiaoming)
# xiaoming.get_money()
#
#
# class Student2(Person):
#
#     def get_money(self):
#         if self.score > 80:
#             print("今年考的不错，可以收压岁钱啦！")
#         else:
#             print("没考好，不好意思收压岁钱")
#         return self.score
#
#     def change_score(self, n):
#         self.score = n
#
#
# xiaobai = Student2("小白", 17, 78)
#
# print(xiaobai)
# xiaobai.get_money()
# xiaobai.change_score(98)
# xiaobai.get_money()

# 一．文件操作（25分）
# （一）文件的读取和写入 （每题5分，共25分）
# 1借助 with open 语句打开当前目录中的 article.txt，将文件里的所有内容读出并显示在屏幕上。

# with open("article.txt", 'r') as at:
#     print(at.read())

# 2利用 with open 在当前目录下生成一个新文件 result.txt，并向其中写入字符串 "Keep coding"。

# with open("result.txt",'w',encoding="utf-8") as rs:
#     rs.write("Keep coding")


# 3通过 with open 以追加方式打开 diary.txt，在文件末尾另起一行写入 "2025-09-10"。

# with open("diary.txt", 'a+') as da:
#     da.write("2025-09-10")

# 4用 with open 打开 config.txt，读取文件最开始的8个字符并将其打印出来。
# with open("config.txt", "r") as cf:
#     print(cf.read(8))

# 5分别以二进制只读和二进制只写模式用 with open 打开 avatar.png 和 avatar_bak.png，将 avatar.png 的内容完整复制到 avatar_bak.png 中。
# with open('avatar.png', 'rb', encoding = 'utf-8') as at:
#     img_data = at.read()
#     with open('avatar_bak.png', 'wb', encoding = 'utf-8') as ata:
#         ata.write(img_data)