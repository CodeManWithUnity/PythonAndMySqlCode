# 1.创建原型抽象类Prototype,并定义一个clone方法
# 2.在clone方法中使用deepcopy 方法创建一个与原始对象完全相同的副本
# 3.创建ConcretePrototype 类，并继承自Prototype类
# 4.定义构造方法，有一个实例属性value
# 5.创建一个get_value方法，该方法返回实例属性的值
# 6.定义一个打印方法，将value值打印出来
# 7.定义一个析构方法，输出“我是析构方法”
# 8.实例化ConcretePrototype 对象，并传入original
# 9.调用clone方法，输出original
# import copy
# from abc import ABC, abstractmethod
#
# class Prototype(ABC):
#     @abstractmethod
#     def clone(self):
#         return copy.deepcopy(self)
#
# class ConcretePrototype(Prototype):
#     def __init__(self, value):
#         self.value = value
#
#     def get_value(self):
#         return self.value
#
#     def print_value(self):
#         print(self.value)
#
#     def __del__(self):
#         print("我是析构方法")
#
#     def clone(self):
#         return super().clone()
#
#
# original_obj = ConcretePrototype('original')
#
# clone_obj = original_obj.clone()
# print(clone_obj.get_value())  # 直接输出值
# clone_obj.print_value()


# 1.创建一个动物类Animal
# 2.定义构造方法传入name参数
# 3.定义speak方法，返回‘aowu’
# 4.创建一个Dog类，继承自Animal，并重写speak方法返回‘汪’
# 5.创建一个Cat类，继承自Animal，并重写speak方法返回‘喵’
# 6.创建一个动物工厂类AnimalFactory，并创建一个create_animal方法传入动物类
# 型animal_type和名字name参数
# 7.在create_animal方法中根据传入的参数选择返回Dog类或Cat类
# 8.创建一个AnimalFactory对象，然后使用它来创建Dog和Cat对象
# 9.调用它们的speak()方法来输出不同的声音
#
# class Animal:
#
#     def __init__(self, name):
#         self.name = name
#
#     def speak(self):
#         return "aowu"
#
#
# class Dog(Animal):
#
#     def speak(self):
#         return '汪'
#
#
# class Cat(Animal):
#
#     def speak(self):
#         return "喵"
#
#
# class AnimalFactory:
#
#     def create_animal(self, animal_type, name):
#         if animal_type.lower() == 'dog':  # 转小写避免大小写问题
#             return Dog(name)
#         elif animal_type.lower() == 'cat':
#             return Cat(name)
#         else:
#             print(f"错误不支持传入{animal_type}类型的动物")
#             return None
#         self.animal_type = animal_type
#         self.name = name
#
#
# animal_factory = AnimalFactory()
# dog = animal_factory.create_animal('dog', '旺财')
# cat = animal_factory.create_animal('cat', '咪咪')
# if dog:
#     print(f"{dog.name}:{dog.speak()}")
# if cat:
#     print(f"{cat.name}:{cat.speak()}")


# 1.定义了一个名为 Singleton 的类，它包含一个 _instance 属性
# 2.定义了一个 __new__ 方法
# 3.检查 _instance 属性是否为 None，如果不是，则返回 _instance 属性的值。如果 _instance 属性为 None，则调用父类的 __new__ 方法创建一个新实例，并将其存储在 _instance 属性中
# 4.定义一个打印方法，返回‘我是一个单例类’
# 5.写一个静态方法，输出‘确实是一个单例类’
# 6.使用这个单例模式，分别创建两个Singleton类的实例
# 7.判断两个Singleton类的实例是否为同一个实例
# 8.调用任意一个对象的打印方法
# 9.调用任意一个对象的静态

# class Singleton:
#     _instance = None
#
#     # 定义new方法
#     def __new__(cls, *args, **kwargs):
#         if cls._instance == None:
#             cls._instance = super().__new__(cls)
#         return cls._instance
#
#     def print_info(self):
#         print("我是一个单例类")
#         return "我是一个单例类"
#
#     @staticmethod
#     def static_method():
#         print("确实是一个单例类")
#
#
# instance1 = Singleton()
# instance2 = Singleton()
# print(f"instance1 和 instance2 是否是同一个实例：{instance1 is instance2}")
# instance1.print_info()
# instance2.static_method()
