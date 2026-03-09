# os与sys模块
import os,sys
os.system("wegame.exe")
# print(os.name)
# 获取当前的工作目录，返回值：字符串
# print(os.getcwd())

#修改目录当前目录(传入的字符串)
# os.chdir("d:/tmp")
# print(os.getcwd())

# 目录的创建（如果已经存在了后面再创建会报错）
# os.mkdir("temp")
# os.makedirs('目录测试/a/b/c')
# os.makedirs('目录测试/a/b/c', exist_ok=True)


# 目录的删除
# os.rmdir('rm')
# os.removedirs('rm')

# 删除完了会检查上层目录是否还有东西，没有的话就直接删了
# os.removedirs('aaa/bbb/ccc')

# 目录和文件的重命名
# 必须满足前面的文件存在后面的文件不存在
# os.rename("")

# remove只能删除文件不能删除文件夹
# os.remove()

# 列出目录下的所有内容 返回的是一个列表
# print(os.listdir())


# 路径拼接
# os.path.join("a", "b", "c")


# 路径判断

# 判断这个目录是不是文件夹（目录）
# os.path.isdir("path")

# 判断这个目录是不是文件
# os.path.isfile("path")

# 判断目录是否存在
# os.path.exists("path")


# 路径信息
# os.path.getsize(filename=)

# 获取当前文件的绝对路径
# os.path.abspath

# 获取文件的大小
# os.path.getsize(filename)


# os.path.basename()
# os.path.dirname()

# os与sys模块


# 案例
# 使用sys模块实现依据一个数字5和字符串'hello'，实现打印5遍'hello'。

# alist = sys.argv








# 获取当前主机信息：操作系统名称
# print(os.name)

# 获取Python解释程序的版本信息
# import sys
# print(sys.version)

# import sys
# alist=sys.argv
# for index, value in enumerate(alist):
#     print('index:{}  type:{}   value:{}'.format(index, type(value), value))

# 获取当前文件名

# 带后缀
# ads_path = os.path.abspath('tenth_unit.py')
# print(ads_path)

# print(os.path.basename(ads_path))
# 不带后缀
# print(os.path.splitext(os.path.basename(ads_path))[0])

# 获取当前文件的绝对路径
# abs_path = os.path.abspath('tenth_unit.py')
# print(abs_path)
# 获取当前工作目录
# print(os.getcwd())
# 获取当前工作目录中所有文件和目录
# items = os.listdir(os.getcwd())
#
# for item in items:
#     print(f"{item}\n")

# 创建一个空目录
# os.makedirs("KongDir", exist_ok=True)
# 获取当前工作目录中所有文件和目录的绝对路径
# current_dirlist = os.listdir(os.getcwd())
# # print(current_dirlist)
#
# juedui_path_list = []
#
# for item in current_dirlist:
#     abs_path = os.path.abspath(item)
#     juedui_path_list.append(abs_path)
#
# for item in juedui_path_list:
#     print(item)

# 案例