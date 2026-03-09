# 1.算法题:
# 一张纸的厚度是 0.1 毫米，每次将纸对折，纸的厚度会翻倍。编写一个函数，计算对折多少次后纸的厚度会超过珠穆朗玛峰的高度（8848 米）
# 评分标准：
# a.自己分析时间复杂度（3分）
# b.结果正确（7分）
import math

# 0.1mm = 0.0001m
# def zhe_zhi(houdu):
#     num = 1
#     while houdu <= 8848000:
#         houdu = houdu * 2
#         num += 1
#     return num - 1
#
# print(f"一共需要折{zhe_zhi(0.1)}次能超过珠穆朗玛峰的高度")
# 时间复杂度是O(logn)

# 2.算法题：
# 给定一个整数数组 nums 和一个整数 k，将数组中的元素向右移动k 个位置。例如，当 k = 3 时，数组 [1, 2, 3, 4, 5, 6, 7] 应变为 [5, 6, 7, 1, 2, 3, 4]
# 评分标准：
# a.自己分析时间复杂度（2分）
# b.结果正确（3分）
# nums = [1, 2, 3, 4, 5, 6, 7]
# k = 3
# 切片法
# def operation(nums, k):
#     n = len(nums)
#     k = k % n
#     nums = nums[-k : n] + nums[0 : -k]
#     return nums
# result_nums = operation(nums,k)
# print(result_nums)


# def reverse(nums, start, end):
#     while start < end:
#         nums[start], nums[end] = nums[end], nums[start]
#         start += 1
#         end -= 1
# # 反转数组
# def operation(nums, k):
#     n = len(nums)
#     k = k % n
#     # 反转整个数组
#     reverse(nums, 0, n - 1)
#     #反转前半部分
#     reverse(nums, 0, k - 1)
#     # 反转后半部分
#     reverse(nums, k, n - 1)
#     print(nums)
#
# operation(nums,k)

# 3算法题：
# 1.计算列表元素之和
# 题目描述：给定一个整数列表，不使用 Python 的内置 sum 函数，计算列表中所有元素的总和。 示例： 输入: [1, 2, 3, 4, 5] 输出: 15
# 评分标准：
# a.自己分析时间复杂度（2分）
# b.结果正确（3分）
# nums = [1, 2, 3, 4, 5]
#
# def calculte(nums):
#     total = 0
#     for item in nums:
#         total += item
#     return total
#
# print(calculte(nums))
# 4算法题：
# 1.合并两个字典并更新值
# 题目描述
# 编写一个函数，接收两个字典作为参数，将这两个字典进行合并。如果两个字典中有相同的键，那么合并后
# 的字典中该键对应的值为第二个字典中该键的值
# （即第二个字典的值会覆盖第一个字典中相同键的值），最后返回合并后的字典。
# 示例
# 输入：
# dict1 = {'a': 1, 'b': 2}
# dict2 = {'b': 3, 'c': 4}
# 输出：
# 	{'a': 1, 'b': 3, 'c': 4}
# 评分标准：
# a.自己分析时间复杂度（2分）
# b.结果正确（3分）

# dict1 = {'a': 1, 'b': 2}
# dict2 = {'b': 3, 'c': 4}
#
#
# def dic_add(dict1, dict2):
#     result_dict = dict1.copy()
#     for key in dict2:
#         result_dict[key] = dict2[key]
#     return result_dict
#
#
# result_dict = dic_add(dict1, dict2)
# print(result_dict)
# 5.算法题：
# 1. 找出列表中的偶数 题目描述：找出给定整数列表中的所有偶数，并将它们存储在一个新列
# 表中返回。 示例： 输入: [1, 2, 3, 4, 5, 6] 输出: [2, 4, 6]
# 评分标准：
# a.自己分析时间复杂度（2分）
# b.结果正确（3分）

# num_list = [1, 2, 3, 4, 5, 6]
#
#
# def find_oushu(num_list):
#     resultnum_list = []
#     for item in num_list:
#         if item % 2 == 0:
#             resultnum_list.append(item)
#     return resultnum_list
#
# print(find_oushu(num_list))


# 6.算法题：
# 1. 计算阶乘
# 题目描述：计算给定正整数的阶乘。一个正整数 n 的阶乘是所有小于及等于 n 的正整数的积，记为 n!。
# 示例： 输入: 5 输出: 120（因为 5! = 5 * 4 * 3 * 2 * 1 = 120）
# 评分标准：
# a.自己分析时间复杂度（2分）
# b.结果正确（3分）

# def jie_chen(n):
#     if n < 1:
#         print("你输入的数字不符合规范，请重新输入")
#         return None
#     elif n == 1:
#         return 1
#     else:
#         return n * jie_chen(n - 1)
#
#
# result_num = jie_chen(5)
# print(result_num)
# 时间复杂度On

# 7.算法题：
# 1. 列表元素去重
# 题目描述：不使用 Python 的内置 set函数，去除给定列表中的重复元素，返回一个
# 没有重复元素的新列表，且保持元素的原有顺序。
# 示例： 输入: [1, 2, 2, 3, 4, 4, 5]
# 输出: [1, 2, 3, 4, 5]
# 评分标准：
# a.自己分析时间复杂度（2分）
# b.结果正确（3分）
# nums_list = [1, 2, 2, 3, 4, 4, 5]
#
#
# def quchong(nums_list):
#     result_nums = []
#     for item in nums_list:
#         if item not in result_nums:
#             result_nums.append(item)
#     return result_nums
#
#
# print(quchong(nums_list))


# 时间复杂度On
# 8.算法题：
# 1. 检查列表是否有序
# 题目描述：不使用 Python 的内置排序函数，判断给定列表是否按升序排列
# 示例： 输入: [1, 2, 3, 4, 5] 输出: True
# 输入: [1, 3, 2, 4, 5] 输出: False
# 评分标准：
# a.自己分析时间复杂度（2分）
# b.结果正确（3分）

# nums_list = [1, 3, 2, 4, 5]
#
# def isasc(nums_list):
#     isasc = True
#     for i in range(1, len(nums_list), 1):
#         if nums_list[i] < nums_list[i - 1]:
#             isasc = False
#     return isasc
#
# print(isasc(nums_list))
# 时间复杂符On
# 9.算法题：
# 1. 找出两个列表的交集
# 题目描述：找出两个给定整数列表的交集元素，返回一个包含交集元素的新列表，且每个元素只出现一次。
# 示例： 输入: [1, 2, 3, 4] 和 [3, 4, 5, 6] 输出: [3, 4]
# 评分标准：
# a.自己分析时间复杂度（2分）
# b.结果正确（3分）
# nums_list1 = [1, 2, 3, 4]
# nums_list2 = [3, 4, 5, 6]
#
#
# def find_intersec_nums(nums_list1, nums_list2):
#     result_nums = []
#     temp_nums_list = nums_list1.copy()
#     for item in nums_list2:
#         if item in temp_nums_list:
#             result_nums.append(item)
#     return result_nums
#
#
# print(find_intersec_nums(nums_list1, nums_list2))
# 时间复杂度On
# 10.算法题：
# 1.给定一个整数列表 nums ，如果列表中存在重复元素，返回 True ；如果列表中每个元素都不
# 相同，返回 False。例如，nums = [1,2,3,1]，返回 True；nums = [1,2,3,4]，返回 False。
# 评分标准：
# a.自己分析时间复杂度（2分）
# b.结果正确（3分）

# nums = [1, 2, 3, 1]
#
#
# def is_have_nums(nums):
#     nums_set = set(nums)
#     return not len(nums_set) == len(nums)
#
#
# print(is_have_nums(nums))

# 时间复杂度On

# 11.算法题：
# 1.编写一个算法来判断一个数 n 是不是快乐数。对于一个正整数，每一次将该数替换为它每个位置上的数字的平方和，然后重复这个过程直到这个数变
# 为 1，也可能是无限循环但始终变不到 1。如果可以变为 1，那么这个数就是快乐数。例如，n = 19，返回 True，因为 1^2 + 9^2 = 82，
# 8^2 + 2^2 = 68，6^2 + 8^2 = 100，1^2 + 0^2 + 0^2 = 1。
# 评分标准：
# a.自己分析时间复杂度（2分）
# b.结果正确（3分）

# def is_happy(n):
#     seen = set()
#     while n != 1 and n not in seen:
#         seen.add(n)
#         square_num = 0
#         while n > 0:
#             # 个->十->百-千
#             num = n % 10
#             square_num += num ** 2
#             n = n // 10
#         n = square_num
#     return n == 1
# #
# print(is_happy(225))
# print(is_happy(19))

# 12.算法题：
# 1、生成指定长度的斐波那契数列。斐波那契数列的前两个数是 0 和 1，后面的数是前两个数
# 之和。例如，输入 5，输出 [0, 1, 1, 2, 3]
# 评分标准：
# a.自己分析时间复杂度（2分）
# b.结果正确（3分）

# def fibonacci_num(n):
#     # 边界条件：第1个斐波那契数是0，第2个是1
#     if n == 1:
#         return 0
#     elif n == 2:
#         return 1
#     # 递归公式：第n个数 = 第n-1个数 + 第n-2个数
#     else:
#         return fibonacci_num(n - 1) + fibonacci_num(n - 2)
#
#
# # 生成指定长度的斐波那契数列
# def generate_fibonacci_recursive(length):
#     # 处理边界：长度≤0返回空列表
#     if length <= 0:
#         return []
#     # 初始化空列表存储结果
#     fib_list = []
#     # 循环调用递归函数，收集1~length个斐波那契数
#     for i in range(1, length + 1):
#         fib_list.append(fibonacci_num(i))
#     return fib_list
#
# print(generate_fibonacci_recursive(30))

# 时间复杂度 O2^n


# 13.算法题：
# 1、给定一个整数，判断它是否为质数（即大于 1 且除了 1 和它自身外，不能被其他自
# 然数整除的数）。例如，输入 7，输出 True；输入 8，输出 False。
# 评分标准：
# a.自己分析时间复杂度（2分）
# b.结果正确（3分）
#
# def is_zhishu(num):
#     iszhishu = True
#     if num < 1:
#         return False
#     elif num == 2 or num == 3:
#         return True
#     else:
#         for i in range(2, num - 1, 1):
#             if num % i == 0:
#                 iszhishu = False
#     return iszhishu
#
# print(is_zhishu(4))
# 时间复杂度On
# 14.算法题：
# 1、给定一个整数列表，计算列表中所有奇数的平方和。例如，输入 [1, 2, 3, 4]，输出
# 10（因为 1^2 + 3^2 = 1 + 9 = 10）
# 评分标准：
# a.自己分析时间复杂度（2分）
# b.结果正确（3分）
# nums_list = [1, 2, 3, 4]
#
#
# def jishu_pingfanghe(nums_list):
#     result = 0
#     for item in nums_list:
#         if item % 2 != 0:
#             # 奇数
#             result += item ** 2
#
#     return result
#
#
# print(jishu_pingfanghe(nums_list))
# 时间复杂度On
# 15.算法题：
# 1、给定一个列表，统计其中不同元素的个数。例如，输入 [1, 2, 2, 3, 3, 3]，输出 3。
# 评分标准：
# a.自己分析时间复杂度（2分）
# b.结果正确（3分）

# nums_list = [1, 2, 2, 3, 3, 3]
#
# def count_defficent(nums_list):
#     result_list = []
#     for item in nums_list:
#         if item not in result_list:
#             result_list.append(item)
#     return len(nums_list) - len(result_list)
#
# print(count_defficent(nums_list))
# 时间复杂度On
# 16.算法题：
# 1、给定一个整数，判断它是否为完全平方数（即某个整数的平方）。例如，输
# 入 9，输出 True；输入 10，输出 False。
# 评分标准：
# a.自己分析时间复杂度（2分）
# b.结果正确（3分）

# def is_wanquan_sqrt(n):
#     if n < 0:
#         return False
#     if n == 0 or n == 1:
#         return True
#
#     left = 1
#     right = n // 2
#
#     while left <= right:
#         mid = (left + right) // 2
#         square = mid * mid
#
#         if square == n:
#             return True
#         elif square < n:
#             # 向右偏移
#             left = mid + 1
#         else:
#             right = mid - 1
#     return False
#
# print(is_wanquan_sqrt(5))
# print(is_wanquan_sqrt(25))
# print(is_wanquan_sqrt(15))
# print(is_wanquan_sqrt(625))
# 时间复杂度ologn

# 17.算法题：
# 1、给定一个字典，找出值最大的键。如果有多个键对应的值相同且最大
# ，返回任意一个。例如，输入 {1: 3, 2: 5, 3: 5}，输出 2 或 3。
# 评分标准：
# a.自己分析时间复杂度（2分）
# b.结果正确（3分）
# num_dict = {1: 3, 2: 5, 3: 5}

#
# def find_max_key_optimized(nums_dict):
#     if not nums_dict:
#         return None
#     max_num = max(nums_dict.values())
#     for key, value in nums_dict.items():
#         if value == max_num:
#             return key
#
#
# print(find_max_key_optimized(num_dict))


# 时间复杂度
# 18.算法题On：
# 1、给定一个字符串，计算其中数字字符的个数。例如，输入 "hello123world"，输出 3。
# 评分标准：
# a.自己分析时间复杂度（2分）
# b.结果正确（3分）

# def tojidigtalnum(str):
#     result = 0
#     for char in str:
#         if char.isdigit():
#             result += 1
#     return result
# 时间复杂度是On

# 19.算法题：
# 1.小王投资 10000 元，每年的投资回报率是 15%，但每年要扣除 200 元的管理费。编写
# 一个函数，计算经过 n 年后，小王的投资总额是多少。
# 评分标准：
# a.自己分析时间复杂度（2分）
# b.结果正确（3分）

# def cal_total_money(year):
#         benjin = 10000
#         while year > 0:
#             benjin = benjin * 1.15 - 200
#             year -= 1
#         return benjin
#
# print(cal_total_money(1))


# 时间复杂度是On
# 20.算法题：
# 1. 有一对兔子，从出生后第 3 个月起每个月都生一对兔子，小兔子长到
# 第三个月后每个月又生一对兔子。假如兔子都不死，编写一个函数，计算第 n 个月有多少对兔子
# 评分标准：
# a.自己分析时间复杂度（2分）
# b.结果正确（3分）
# def count_rabbits_recursive(n):
#     # 边界校验：月份必须是正整数
#     if not isinstance(n, int) or n < 1:
#         return 0  # 非法输入返回0
#     # 递归终止条件：第1、2个月都是1对
#     if n == 1 or n == 2:
#         return 1
#     # 递归公式：第n个月 = 第n-1个月 + 第n-2个月
#     return count_rabbits_recursive(n - 1) + count_rabbits_recursive(n - 2)
#
#
# # 测试用例
# print(count_rabbits_recursive(1))   # 1
# print(count_rabbits_recursive(3))   # 2
# print(count_rabbits_recursive(6))   # 8
# print(count_rabbits_recursive(10))  # 55
#
#
# 时间复杂度On^2