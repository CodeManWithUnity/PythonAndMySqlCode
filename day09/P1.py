# 创建一个类MyBirth
# 添加构造方法，参数birthStr，创建MyBirth类对象时传递的参数格式如“2023-8-16”
# 对象属性：bYear，对象的出生年份（提示：使用datetime模块，获取年份）
# 对象属性：bMonth，对象的出生月份（提示：使用datetime模块，获取月份）
# 对象属性：bDay，对象出生当月的第几天（提示：使用datetime模块，获取日）
# 添加对象方法getYear，返回对象属性bYear的值
# 添加对象方法getMonth，返回对象属性bMonth的值
# 添加对象方法getDay，返回对象属性bDay的值
# 创建一个对象xiaoming，调用所有方法
# import datetime, time
#
#
# class MyBirth(object):
#     def __init__(self, birthStr):
#         # 解析日期字符串
#         birth_date = datetime.datetime.strptime(birthStr, "%Y-%m-%d")
#         print(birth_date)
#         # 设置对象属性
#         self.bYear = birth_date.year
#         self.bMonth = birth_date.month
#         self.bDay = birth_date.day
#
#     def getYear(self):
#         return self.bYear
#
#     def getMonth(self):
#         return self.bMonth
#
#     def getDay(self):
#         return self.bDay
#
#
# xiaoming = MyBirth("2023-8-16")
# print(xiaoming.getDay())
# print(xiaoming.getMonth())
# print(xiaoming.getYear())

# 算法题：
# 1.找出数组中只出现一次的数字。给定一个数组，其中除了两个数字只出现一次之外，其余数字都出现了两次。请找出这两个只出现一次的数字。
# 示例：输入 [1,2,2,3,4,4]，输出[1,3]
# 评分标准：
# a.自己分析时间复杂度（3分）
# b.结果正确（7分）
# num_list = [1, 2, 2, 3, 4, 4]
# num_set = set(num_list)


# def find_only_once(nums):
#     once_set = set()
#     for num in nums:
#         if num in once_set:
#             once_set.remove(num)
#         else:
#             once_set.add(num)
#     return once_set
#
#
# once_set = find_only_once(num_list)
# for item in once_set:
#     print(item)

# 时间复杂度为O(n)