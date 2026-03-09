# 1、捕获文件不存在的异常，并抛出异常。
# 2、使用异常处理，定义一个函数func(listinfo)
#       listinfo为列表，listinfo = [133, 88, 24, 33, 232, 44, 11, 44]，返回列表中小于100且为偶数的数。
# def read_file_safely(filename):
#     try:
#         with open(filename, 'r', encoding='utf-8') as file:
#             content = file.read()
#             print(f"文件'{filename}'读取成功。")
#             return content
#     except FileNotFoundError:
#         print("文件未找到")
#         return None
#     except Exception as e:
#         print(f"读取文件'{filename}'时发生未知错误：{e}")
#         return None
#     finally:
#         pass

# def func(listinfo):
#     result = []
#     try:
#         if not isinstance(listinfo,list):
#             raise TypeError("输入的参数必须是一个列表")
#             # 遍历列表中的每个元素
#         for item in listinfo:
#             # 尝试将元素转换为整数并进行判断
#             # 如果元素不是数字，int()会引发ValueError
#             num = int(item)  # 使用int()可以处理字符串数字，如'88'
#             if num < 100 and num % 2 == 0:
#                 result.append(num)
#     except TypeError as te:
#         # 处理输入类型错误
#         print(f"类型错误: {te}")
#         return []
#     except ValueError:
#         # 处理列表元素无法转换为数字的情况
#         print("错误：列表中包含非数字元素，无法进行数值判断。")
#         return []
#     except Exception as e:
#         # 捕获其他所有未预料的异常
#         print(f"处理列表时发生未知错误: {e}")
#         return []
#     else:
#         # 如果没有发生异常，正常返回结果
#         return result
#     finally:
#         # finally块无论是否发生异常都会执行[2](@ref)[4](@ref)
#         print(f"函数处理完成。输入列表为: {listinfo}")