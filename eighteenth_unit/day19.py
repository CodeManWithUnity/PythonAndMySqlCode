import pymysql

# 1.创建数据库db_bw2024
# 2.查看建库信息
# 3.进入db_bw2024数据库
# 4.创建院系表college，定义字段如下：（中文不用写，仅作提示用）
# 院系编号aid 可变长字符串 长度为5 主键
# 学院名称academy 可变长字符串 长度为10
# 学院系名称department 可变长字符串 长度为20
# 5.创建班级表class，表结构如下：（中文不用写，仅作提示用）
# 序号no 可变长字符串 长度为5　主键
# 班级名称classname 可变长字符串 长度为10
# 班级位置location　可变长字符串 长度为10
# 最高薪资hi_sal　整型　非负
# 最低薪资low_sal　整型　非负
# 学院编号aca 外键 关联到院系表的院系编号aid
# 6.查看class与college的表结构
# 7.在college表中放入数据记录如下:
# 图片1
# 8.在class表中存入数据如下：
# 图片2
# 9.分别查看两个表的所有数据

# connect = pymysql.Connect(
#     host='127.0.0.1',
#     port=3306,
#     user='root',
#     password='password',
#     db='mysql',
#     charset='utf8mb4'
# )
# try:
#     # 获取游标
#     cursor = connect.cursor()
#     # 创建数据库
#     create_db_sql = 'create database if not exists db_bw2024 charset utf8mb4;'
#     cursor.execute(create_db_sql)
#
#     # 查看建库信息
#     showdbinfo_sql = 'show create database db_bw2024;'
#     cursor.execute(showdbinfo_sql)
#     print(cursor.fetchone())
#
#     # 进入数据库
#     usedb_sql = 'use db_bw2024;'
#     cursor.execute(usedb_sql)
#
#
#     def createtable(sql):
#         try:
#             cursor.execute(sql)
#         except Exception as e:
#             print(e)
#
#
#     # 创建院系表
#     createtable_sql1 = '''
#     create table if not exists college(
#     aid varchar(5) primary key,
#     academy varchar(10),
#     department varchar(20)
#     )
#     '''
#     createtable(createtable_sql1)
#
#     createtable_sql2 = '''
#     create table if not exists class(
#     no varchar(5) primary key,
#     classname varchar(10),
#     location varchar(10),
#     hi_sal int unsigned,
#     low_sal int unsigned,
#     aca varchar(5),
#
#     foreign key (aca) references college(aid)
#     )
#     '''
#     createtable(createtable_sql2)
#
#     # 查看表结构
#
#     cursor.execute("desc college;")
#     for i in cursor.fetchall():
#         print(i)
#     cursor.execute("desc class;")
#     for i in cursor.fetchall():
#         print(i)
#
#     # 在college表中插入数据
#     insertdata_sql1 = '''insert into college(aid,academy,department)values
#     ('01','网站','互联网工程系'),
#     ('02','物联网','工程系'),
#     ('03','移动','移动智能系'),
#     ('04','移动','测试开发系'),
#     ('05','游戏','产品开发系'),
#     ('06','游戏','虚拟现实系'),
#     ('07','云计算','云架构系'),
#     ('08','软工','互联网工程系'),
#     ('09','网工','云架构系');
#     '''
#
#     cursor.execute(insertdata_sql1)
#
#     insertdata_sql2 = '''insert into class(no,classname,location,hi_sal,low_sal,aca)values
#     ('01','1711A','上海',20500,10500,'03'),
#     ('02','1706A','北京',18200,9100,'01'),
#     ('03','1706B','北京',21300,9100,'03'),
#     ('04','1707A','北京',19100,10700,'02'),
#     ('05','1709B','天津',18800,10400,'03'),
#     ('06','1707C','天津',19600,9700,'01'),
#     ('07','1708A','上海',18800,9200,'03'),
#     ('08','1708B','北京',20200,9500,'02'),
#     ('09','1708C','上海',19400,10700,'06'),
#     ('10','1810B','北京',21400,8700,'05'),
#     ('11','1810A','天津',19800,9700,'04'),
#     ('12','1811A','天津',19800,10600,'02');
#     '''
#     cursor.execute(insertdata_sql2)
#
#     # 分别查看两个表的所有数据
#     selecttable_sql1 = 'select* from college;'
#     cursor.execute(selecttable_sql1)
#     for item in cursor.fetchall():
#         print(item)
#
#     selecttable_sql2 = "select* from class;"
#     cursor.execute(selecttable_sql2)
#     for item in cursor.fetchall():
#         print(item)
#     # 一块查看两个表的所有数据
#     showdatainner_sql = 'select* from college inner join class where class.aca = college.aid'
#     cursor.execute(showdatainner_sql)
#     for item in cursor.fetchall():
#         print(item)
#     connect.commit()
# except Exception as e:
#     print(e)
#     connect.rollback()
# finally:
#     if cursor:
#         cursor.close()
#     if connect:
#         connect.close()
#     print("数据库操作完毕")

# connect = pymysql.Connect(
#     host='127.0.0.1',
#     port=3306,
#     user='root',
#     password='password',
#     db='mysql',
#     charset='utf8mb4'
# )
# try:
#     # 1.创建数据库teacher_bw
#     cursor = connect.cursor();
#     createdb_sql = 'create database if not exists teacher_bw charset utf8mb4;'
#     cursor.execute(createdb_sql)
#     # 2.查看建库信息，若字符集不是utf8，请改过来
#     # 查看建库信息
#     showdb_sql = "show create database teacher_bw;"
#     cursor.execute(showdb_sql)
#     # 修改字符集信息
#     alterdb_sql = 'alter database teacher_bw charset utf8mb4;'
#     cursor.execute(alterdb_sql)
#     # 3.进入数据库teacher_bw
#     intodb_sql = 'use teacher_bw;'
#     cursor.execute(intodb_sql)
#     # 4.创建课程表course，各字段要求如下:
#     # 课程号k_id，整型，主键，唯一
#     # 课程名称k_name，可变长字符串，长度为20
#     # 课程所属阶段k_stage，可变长字符串，长度为10
#     createtable_sql1 = '''create table if not exists course(
#     k_id int primary key unique,
#     k_name varchar(20),
#     k_stage varchar(10)
#     );'''
#     cursor.execute(createtable_sql1)
#     # 5.创建教师表teacher，各字段要求如下:
#     # 教师编号t_id，整型，主键，自增长
#     # 教师姓名t_name，可变长字符串，长度为10，唯一
#     # 教师年龄 t_age，整型，非空
#     # 教师性别 t_sex,枚举类型，数值有“f”,“m”
#     # 教师评分 t_score，浮点型，非空非负
#     # 教师工资 t_salary，整型，非空
#     # 课程号k_id，整型，外键，关联course表中k_id
#     createtable_sql2 = '''create table if not exists teacher(
#     t_id int primary key auto_increment,
#     t_name varchar(10) unique,
#     t_age int not null,
#     t_sex enum ('f','m'),
#     t_score float unsigned not null,
#     t_salary int not null,
#     k_id int,
#     foreign key (k_id) references course(k_id)
#     );
#     '''
#     cursor.execute(createtable_sql2)
#     # 6.查看两张表的表结构
#     desctable_sql1 = 'desc course;'
#     cursor.execute(desctable_sql1)
#     for i in cursor.fetchall():
#         print(i)
#
#     desctable_sql2 = 'desc teacher;'
#     for i in cursor.fetchall():
#         print(i)
#
#     # 7.在课程表course中插入以下数据
#     insertdata_sql1 = '''insert into course(k_id,k_name,k_stage)values
#     (1,'python基础1','python基础'),
#     (2,'python基础2','python基础'),
#     (3,'数理1','数理'),
#     (4,'数理2','数理'),
#     (5,'机器学习1','机器学习'),
#     (6,'机器学习2','机器学习');
#     '''
#     cursor.execute(insertdata_sql1)
#     insertdata_sql2 = '''insert into teacher(t_id,t_name,t_age,t_sex,t_score,t_salary,k_id)values
#     (1,'刘冰冰',25,'m',98.1,20800,1),
#     (2,'郑巧',35,'f',85.2,20800,3),
#     (3,'何大成',42,'f',86.3,19800,5),
#     (4,'王飞',23,'m',94.1,17999,4),
#     (5,'王燕',54,'m',92.5,30452,6),
#     (6,'曾凯',52,'f',96.0,36954,2),
#     (7,'白龙',41,'f',95.4,19865,4),
#     (8,'孙丽',26,'m',89.4,42103,5),
#     (9,'郑中',34,'f',96.1,14030,2),
#     (10,'李二宁',50,'m',94.2,54029,1),
#     (11,'范大成',34,'f',97.0,42030,3);
#     '''
#     cursor.execute(insertdata_sql2)
#     # 图片3
#     # 8.在教师表teacher中插入以下数据
#     # 图片4
#     # 9.分别查询两个表的所有记录
#     selectdb_sql1 = 'select* from course;'
#     cursor.execute(selectdb_sql1)
#     for item in cursor.fetchall():
#         print(item)
#     selectdb_sql2 = 'select* from teacher;'
#     cursor.execute(selectdb_sql2)
#     for item in cursor.fetchall():
#         print(item)
#     showdatainner_sql = 'select* from courses inner join teacher where course.k_id = teacher.k_id'
#
#
#     # 提交事务
#     connect.commit()
# except Exception as e:
#     print(e)
#     connect.rollback()
# finally:
#     if cursor:
#         cursor.close()
#     if connect:
#         connect.close()
#     print("数据库操作完毕")

# connect = pymysql.Connect(
#     host='127.0.0.1',
#     port=3306,
#     user='root',
#     password='password',
#     db='mysql',
#     charset='utf8mb4'
# )
# try:
#     # 1.查看所有数据库
#     cursor = connect.cursor()
#     showdatabases_sql = 'show databases;'
#     cursor.execute(showdatabases_sql)
#     print('\n'.join(str(item) for item in cursor.fetchall()))
#
#     # 2.创建数据库day19，指定字符集utf8
#     createdb_sql = 'create database if not exists day19 charset utf8mb4;'
#     cursor.execute(createdb_sql)
#     # 3.进入day19数据库
#     usedb_sql = 'use day19;'
#     cursor.execute(usedb_sql)
#
#     # 4.创建student表，表字段如下：
#     # id （编号）整型 非负 唯一 自增长 主键
#     # name （姓名 ）可变字符串 长度20
#     # gender （性别） 枚举类型 （男/女/保密）默认值”保密”
#     # birth （生日） date类型
#     # department （院系）  可变字符串 长度20
#
#     createtable_sql1 = '''create table if not exists student(
#     id int unsigned unique auto_increment primary key,
#     name varchar(20),
#     gender enum ('男','女','保密') default '保密',
#     birth date,
#     department varchar(20)
#     );'''
#
#     cursor.execute(createtable_sql1)
#     # 5.创建score表，表结构如下：
#     # id（编号）整型 非负 唯一 自增长 主键
#     # stu_id（学生编号） 整型 非负 唯一 （学生表student的外键）
#     # course_name（课程名称）可变字符串 长度（20）
#     # number（分数）双精度浮点型 默认值0.0 非负 非空
#
#     createtable_sql2 = '''create table if not exists score(
#     id int unsigned unique auto_increment primary key,
#     stu_id int unsigned unique,
#     course_name varchar(20),
#     number decimal(5,1) unsigned default 0.0 not null,
#     foreign key (stu_id) references student(id)
#     );
#     '''
#     cursor.execute(createtable_sql2)
#
#     # 6.分别查看两张表的结构
#     desctable_sql1 = 'desc student;'
#     cursor.execute(desctable_sql1)
#     for item in cursor.fetchall():
#         print(item)
#     desctable_sql2 = 'desc score;'
#     cursor.execute(desctable_sql2)
#     for item in cursor.fetchall():
#         print(item)
#
#     # 7.为student表增加记录如下:
#     # 图片5
#     # 8.为score表增加记录如下:
#     # 图片6
#     insertdata_sql1 = '''insert into student(id,name,gender,birth,department)values
#     (1,'杨幂幂','女','1993-04-13','人工智能'),
#     (2,'赵丽颖','女','1990-05-26','云计算'),
#     (3,'吴尊','男','1991-02-15','大数据'),
#     (4,'迪丽热巴','女','2000-10-20','人工智能'),
#     (5,'马天宇','男','1995-06-22','高翻'),
#     (6,'宋晓波','男','1989-01-10','人工智能');
#     '''
#     cursor.execute(insertdata_sql1)
#     insertdata_sql2 = '''insert into score(id,stu_id,course_name,number)values
#     (1,2,'计算机',80.5),
#     (2,1,'深度学习',90.5),
#     (3,3,'计算机',85.5),
#     (4,5,'英语',98),
#     (5,6,'深度学习',95),
#     (6,4,'机器学习',88.5);
#     '''
#     cursor.execute(insertdata_sql2)
#     # 9.分别查询两张表的所有记录
#     selecttabledata_sql = "select* from student inner join score where student.id = score.stu_id;"
#     cursor.execute(selecttabledata_sql)
#     for item in cursor.fetchall():
#         print(item)
# except Exception as e:
#     print(e)
#     connect.rollback()
# finally:
#     if cursor:
#         cursor.close()
#     if connect:
#         connect.close()
#     print("数据库操作完成")