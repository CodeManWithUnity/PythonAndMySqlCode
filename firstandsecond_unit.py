# 私有属性，私有方法和属性装饰器
# 私有属性和私有方法前面加两个下划线即可
# Python常用的装饰器
# class Circle(object):
#
#     def __int__(self,radius):
#        self._radius = radius
#
#     @property
#     def radius(self):
#
#         "获取半径,像属性一样访问就行"
#         print("[getter]获取半径")
#         return self._radius
#
#     @radius.setter
#     def radius(self, value):
#         print("【setter】设置半径")
#         if value < 0:
#             raise ValueError("半径不能为负数")
#         else:
#
#             self._radius = value
#
#     @radius.deleter
#     def radius(self):
#         print("删除半径")
#         del self._radius
#
#     @property
#     def area(self):
#         return 3.1415926 * self._radius ** 2
#
#
# c = Circle(5)
# print(c.radius)
# print(c.area)
#
#
# c.radius = 10
# print(c.radius)
# print(c.area)


# 1．创建学生类Person。
# 2．添加静态方法，showInfo:
# （1）显示信息“龙的传人”;
# 3．添加类属性：country，国籍，默认值为“中国“。
# 4．添加类属性：nation，民族，默认值为“汉族“。
# 5．添加构造方法，添加如下对象属性：
# （1）name，保存学生姓名，默认值为空字符串。
# （2）age，保存学生年龄，默认值为0。
# （3）birth，保存出生日期，默认值为空字符串。
# （4）money，保存工资收入，私有权限，默认值为0。
# 6．添加类方法，获取两个类属性的值。
# 7．添加魔法方法，将所有属性用格式化字符串组合成一个字符串后返回。
# （1）格式如下：
# 国籍：中国
# 民族：汉
# 姓名：？？？
# 年龄：？？？
# 出生日期：？？？
# 8．添加setName方法，修改对象属性name。
# 9．添加getName方法，获得对象属性name的值。
# 10．添加返回age值的方法getAge，利用属性装饰器修饰该方法，并对age值进行修改。
# 11．添加setBirth方法，修改对象属性birth。
# 12．添加getBirth方法，获得对象属性birth的值。
# 13．添加私有属性money的set和get方法。
# 14．添加对象方法info，输出当前对象的个人信息：
# （1）格式如下：
# 姓名—年龄—出生日期—存款
# 15．添加主程序入口，完成如下任务：
# （1）调用静态方法：
#      ①提示：通过对象调用
#      ②提示：通过类名调用；
# （2）创建一个对象。
# （3）修改对象的所有对象属性。
# （4）通过对象方法获得对象的所有属性值，并显示。
# （5）调用info显示对象信息。
# （6）调用对象的打印方法，输出信息；
# （7）再次修改所有对象的属性。
# （8）再次调用对象的打印方法。

class Person(object):

    @staticmethod
    def showInfo(self):
        print("龙的传人")

    country = '中国'
    nation = '汉族'




# 私有属性，私有方法和属性装饰器

