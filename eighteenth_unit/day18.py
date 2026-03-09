# 1.创建数据库day18
# 2.进入day18数据库
# 使用pymysql模块实现以下功能：
# sql语句
# 3.创建一个员工的数据表emp，字段如下：
# 4.编号id 整型 主键 自增
# 5.姓名name 可变长字符串，长度20
# 6.年龄age 整型 非负
# 7.员工工资salary 浮点型 保留1位小数
# 8.插入一行测试数据（自定义数据）
# 9.提交到数据库，关闭游标对象，关闭连接对象
import pymysql

# import pymysql
# connect = pymysql.Connect(
#     host='127.0.0.1',
#     port=3306,
#     user="root",
#     password="password",
#     db='mysql',
#     charset='utf8mb4'
# )
# # 获取游标
# cursor = connect.cursor()
# try:
#     cursor.execute("CREATE DATABASE IF NOT EXISTS day18 CHARACTER SET utf8mb4")
#     cursor.execute("USE day18")
#     create_sql = '''create table if not exists emp(
#     id int primary key auto_increment,
#     name varchar(20),
#     age int unsigned,
#     salary float(10,1)
#     )'''
#     cursor.execute(create_sql)
#     insert_to_table_sql = '''
#     INSERT INTO emp(id,name,age,salary)VALUES
#     (1,'小明',22,10000.0),
#     (2,'小兰',32,12000.0),
#     (3,'小红',25,15600.0),
#     (4,'小刚',29,19000.0);
#     '''
#     cursor.execute(insert_to_table_sql)
#     connect.commit()
# except Exception as e:
#     print(f"事务上传出现异常：{e}")
#     # 回滚
#     connect.rollback()
# finally:
#     if cursor:
#         cursor.close()
#     if connect:
#         connect.close()
#     print("游标和连接已关闭")
#

# 1.创建数据库day18
# 2.进入day18数据库
# 使用pymysql模块实现以下功能：
# 3.创建一个课程表course,各字段要求如下:
# 4.课程号k_id，整型，主键，自增
# 5.课程名称k_name，可变长字符串，长度为20
# 6.课程所属阶段k_stage，可变长字符串，长度为10
# 7.插入一行测试数据（自定义数据）
# 8.查询所有数据
# 9.提交到数据库，关闭游标对象，关闭连接对象

# connect = pymysql.Connect(
#     host="127.0.0.1",
#     port=3306,
#     user="root",
#     password="password",
#     db ='mysql',
#     charset='utf8mb4'
# )
# try:
#     # 获取游标
#     cursor = connect.cursor()
#     # 创建数据库
#     createdb_sql = 'create database if not exists day18 charset utf8mb4;'
#     cursor.execute(createdb_sql)
#     # 进入数据库
#     usedb_sql = 'use day18;'
#     cursor.execute(usedb_sql)
#     create_table_sql = '''CREATE TABLE if not exists course(
#     k_id int PRIMARY KEY AUTO_INCREMENT,
#     k_name VARCHAR(20),
#     k_stage VARCHAR(10)
#     ) ENGINE = InnoDB DEFAULT CHARSET utf8mb4;
#     '''
#     cursor.execute(create_table_sql)
#
#     insert_data_sql = '''
#     INSERT INTO course(k_id,k_name,k_stage)VALUES
#     (2601,'Python基础','阶段一'),
#     (2602,'Python与数据库','阶段二'),
#     (2603,'Python数据分析','阶段三'),
#     (2604,'机器学习','阶段四'),
#     (2605,'实训','阶段五');
#     '''
#     cursor.execute(insert_data_sql)
#     connect.commit()
# except Exception as e:
#     # 事务回滚
#     connect.rollback()
#     print(f"发生异常{e}")
# finally:
#     if cursor:
#         cursor.close()
#     if connect:
#         connect.close()

# 1.创建数据库day18
# 2.进入day18数据库
# 使用pymysql模块实现以下功能：
# 3.创建表teacher,各字段要求如下：
# 4.id  整型，主键
# 5.name  可变长字符串，长度20
# 6.age  整型，非负
# 7.插入一行测试数据（自定义数据）
# 8.查询teacher表的所有数据
# 9.提交到数据库，关闭游标对象，关闭连接对象

connect = pymysql.Connect(
    host='localhost',
    port=3306,
    user='root',
    password='password',
    db='mysql',
    charset='utf8mb4'
)
try:
    # 获取游标
    cursor = connect.cursor()
    # 创建并且进入数据库
    createdb_sql = 'create database if not exists day18 charset utf8mb4;'
    cursor.execute(createdb_sql)
    usedb_sql = "use day18;"
    cursor.execute(usedb_sql)

    create_table_sql = '''create table if not exists teacher(
    id int primary key,
    name varchar(20),
    age int unsigned
    )'''
    cursor.execute(create_table_sql)
    insertdata_sql = '''insert into teacher(id,name,age)values
    (1,'张三',25),
    (2,'李四',35),
    (3,'王五',26),
    (4,'赵六',22)
    '''
    cursor.execute(insertdata_sql)
    connect.commit()
except Exception as e:
    print(e)
    # 事务回滚
    connect.rollback()
finally:
    if cursor:
        cursor.close()
    if connect:
        connect.close()
    print("数据库操作完成")