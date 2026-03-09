# 文件操作
# import shelve

# 打开方式	功能	                 文件存在时	       文件不存在时
# r	        只读方式打开文件	     打开	           报错
# r+	    以读写方式打开文件	     打开	           报错
# w	        只写方式打开文件 	     打开（清空之前内容）  新建
# w+	    以读写方式打开文件	     打开（清空之前内容）  新建
# a	        以追加方式打开文件（写）	 打开，保留之前内容	   新建
# a+	    以读写方式打开文件	     打开，保留之前内容	   新建
# open(file, [mode='r', buffering=-1, encoding=None]）
# file: 必需，文件路径（相对或者绝对路径）
# mode: 可选，文件打开模式，默认为r
# buffering: 可选，设置缓冲
# encoding: 可选，一般使用utf8

# open("hello.txt", mode='w+', encoding="utf-8")

# file_data = open("hello.txt", mode='r', encoding="utf-8")
# print(file_data.read())

# file_data = open("hello.txt", mode='r+', encoding= 'utf-8')
# print(file_data.read())
# file_data.write("Hi")

# file_data = open("hello.txt", 'w+', encoding='utf-8')
# file_data.seek(0)
# print(file_data.read())

# file_data.write("Hello World!")
# file_data.close()
#
# with open("hello.txt", 'r+', encoding="utf-8") as file_data:
#     print(file_data.read())

# f = open("hello.txt", 'a+')
# lines = f.readlines()
# print(lines)

# line = f.readline()
# print(type(line))  #<type 'str'>
# while line:
#    print(line)
# #    line = f.readline()
# f.write("\nHello LiuTao")
# f.close()
# f = open("hello.txt",'r')
# print(f.read())

# f.seek(p,0)  移动到文件第p个字节处，绝对位置
#
# f.seek(p,1)  移动到相对于当前位置之后的p个字节
#
# f.seek(p,2)  移动到相对文章尾之后的p个字节
#
# f.seek(0,0)  移动到文件开头
# f = open("hello.txt",  "w+")
# f.write("hello world")
# f.seek(0,0)
# str = f.read()
# print(str)

# with open("hello.txt","r+",encoding = "utf-8") as file_data:
#     print(file_data.read())
#     index = file_data.tell()
#     print(index)
#     file_data.seek(5,0)
#     file_data.truncate()
#     file_data.seek(0,0)
#     print(file_data.read())

# shelve模块
# import shelve
#
# #生成三个文件分别是：a.txt.bak\a.txt.dat\a.txt.dir
#
# d=shelve.open('a.txt')
#
# #存的时候会生成三个文件，不用管，是python的一种处理机制
#
# d['tom']={'age':18,'sex':'male'}
#
# #可以取出字典中的key对应的value
#
# print(d['tom']['sex'])
#
# #取出tom对应的字典
#
# print(d['tom'])
#
# d.close()


# file_data['tom']['sex']
# 文件操作
# import shelve
#
# zhangsan = {'sex': '男', 'age': 20, 'address': 'beijng'}
#
# lisi = {'sex': '男', 'age': 30, 'address': 'beijng', 'tel': '888888'}
#
# # 存入
# with shelve.open('s.txt') as fp:
#     fp['zhangsan'] = zhangsan  # 以字典形式把数据写入文件
#     fp['lisi'] = lisi
#
# # 读取
# with shelve.open('s.txt') as fp:
#     print(fp['zhangsan'])  # 读取并显示文件内容
#     print(fp['zhangsan']['age'])
#     print(fp['lisi']['tel'])

# import shelve
# zhangsan = {'sex': '男', 'age': 20, 'scores': 100}
# lisi = {'sex': '男', 'age': 22, 'scores': 98}
# wangwu = {'sex': '女', 'age': 20, 'scores': 95}
# with shelve.open('students.txt') as sd:
#     sd['zhangsan'] = zhangsan
#     sd['lisi'] = lisi
#     sd['wangwu'] = wangwu
#     lisi_data = sd['lisi']
#     lisi_data['age'] = 18
#     sd['lisi']= lisi_data
#     print(sd['zhangsan'])
#     print(sd['lisi'])
#     print(sd['wangwu'])
#     print(sd['lisi']['age'])

# pickle模块
# 写入文件
# pickle.dump(obj, file[, protocol])    序列化对象，并将结果数据流写入到文件对象中。
# 必填参数obj表示将要封装的对象
# 必填参数file表示obj要写入的文件对象，file必须以二进制可写模式打开，即“wb”
# 参数protocol是序列化模式，默认值为0，表示以文本的形式序列化。protocol的值还可以是1或2，表示以二进制的形式序列化。
# 读出文件
# result = pickle.load(file)  反序列化对象，将文件中的数据解析为一个Python对象。
# 必填参数file表示要读取的文件对象，file必须以二进制可读模式打开，即“rb”
# result表示读取到的结果
# import  pickle
# data = ['aa', 'bb', 'cc']
#
# #存入
# with open('text', 'wb') as f:
#      pickle.dump(data, f)
# #读取
# with open('text', 'rb') as f:
#      result = pickle.load(f)
#      print(result)

# import pickle
# data = {'name': '张三', 'sex': '男', 'age': 20, 'score':90}
#
# #存入
# with open('text1', 'wb') as t:
#     pickle.dump(data, t)
#
# #读取
# with open('text1', 'rb') as t:
#     content = pickle.load(t)
#     print(content['score'])
