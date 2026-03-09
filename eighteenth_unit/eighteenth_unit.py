import pymysql
def print_all_db(cursor):
    # 获取所有的数据库
    for item in cursor.fetchall():
        print(item)


connect = pymysql.Connect(
    host = 'localhost',
    port= 3306,
    user= 'root',
    password = 'password',
    db = 'mysql',
    charset= 'utf8'
)
# 获取游标
cursor = connect.cursor()
# 获取所有的数据库
sql = "show databases;"
cursor.execute(sql)
# 执行sql语句,传入的参数是sql语句
dbs = cursor.fetchmany(2)

print_all_db(cursor)

cursor.close()

# 关闭链接
connect.close()

