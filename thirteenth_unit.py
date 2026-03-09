# 数据库
# 职场高频使用的SQL语句大全
# 📊 一、基础查询（最常用）
# -- 查询所有列
# SELECT * FROM employees;
#
# -- 查询指定列
# SELECT employee_id, first_name, last_name, salary FROM employees;
#
# -- 去重查询
# SELECT DISTINCT department_id FROM employees;
#
# -- 别名使用（让结果更易读）
# SELECT
#     first_name AS 名,
#     last_name AS 姓,
#     salary * 12 AS 年薪
# FROM employees;

# 2. 条件筛选（WHERE）
# -- 精确匹配
# SELECT * FROM employees WHERE department_id = 10;
#
# -- 范围查询
# SELECT * FROM employees WHERE salary BETWEEN 5000 AND 10000;
#
# -- 模糊查询（%匹配任意字符，_匹配单个字符）
# SELECT * FROM employees WHERE last_name LIKE 'S%';      -- 姓S开头
# SELECT * FROM employees WHERE first_name LIKE '_a%';    -- 第二个字母是a
#
# -- 多值匹配
# SELECT * FROM employees WHERE department_id IN (10, 20, 30);
#
# -- 空值判断（注意不是 = NULL）
# SELECT * FROM employees WHERE manager_id IS NULL;
#
# -- 组合条件（AND/OR/NOT）
# SELECT * FROM employees
# WHERE department_id = 10
#   AND salary > 5000
#   AND hire_date > '2020-01-01';

# 🔢 二、排序与分页（报表必备）
# -- 单字段排序
# SELECT * FROM employees ORDER BY salary DESC;  -- 降序
#
# -- 多字段排序
# SELECT * FROM employees
# ORDER BY department_id ASC, salary DESC;  -- 部门升序，薪资降序
#
# -- 分页查询（MySQL/PostgreSQL）
# SELECT * FROM employees
# ORDER BY employee_id
# LIMIT 10 OFFSET 20;  -- 每页10条，第3页
#
# -- 分页查询（SQL Server）
# SELECT * FROM employees
# ORDER BY employee_id
# OFFSET 20 ROWS FETCH NEXT 10 ROWS ONLY;
#
# -- 分页查询（Oracle）
# SELECT * FROM (
#     SELECT e.*, ROW_NUMBER() OVER (ORDER BY employee_id) AS rn
#     FROM employees e
# ) WHERE rn BETWEEN 21 AND 30;

# 🔗 三、表连接查询（核心技能）

# 1. 内连接（INNER JOIN）- 只返回匹配的行
# -- 查询员工及所在部门名称
# SELECT
#     e.employee_id,
#     e.first_name,
#     d.department_name,
#     l.city
# FROM employees e
# INNER JOIN departments d ON e.department_id = d.department_id
# INNER JOIN locations l ON d.location_id = l.location_id;
#
# -- 自连接（查询员工及其上级）
# SELECT
#     e.first_name AS 员工,
#     m.first_name AS 上级
# FROM employees e
# LEFT JOIN employees m ON e.manager_id = m.employee_id;


# 2. 外连接（LEFT/RIGHT/FULL JOIN）
# -- LEFT JOIN：保留左表所有记录
# SELECT
#     d.department_name,
#     COUNT(e.employee_id) AS 员工数
# FROM departments d
# LEFT JOIN employees e ON d.department_id = e.department_id
# GROUP BY d.department_name;
#
# -- FULL JOIN：保留两边所有记录（MySQL不支持，可用UNION模拟）
# SELECT * FROM employees e
# FULL OUTER JOIN departments d ON e.department_id = d.department_id;


# 3. 交叉连接（笛卡尔积，慎用！）
# -- 生成所有可能的组合
# SELECT e.name, d.department_name
# FROM employees e
# CROSS JOIN departments d;

# 📈 四、聚合与分组（数据分析核心）
# -- 基础聚合函数
# SELECT
#     COUNT(*) AS 总人数,
#     COUNT(DISTINCT department_id) AS 部门数,
#     SUM(salary) AS 总薪资,
#     AVG(salary) AS 平均薪资,
#     MAX(salary) AS 最高薪资,
#     MIN(salary) AS 最低薪资
# FROM employees;
#
# -- 分组统计（GROUP BY）
# SELECT
#     department_id,
#     job_id,
#     COUNT(*) AS 人数,
#     ROUND(AVG(salary), 2) AS 平均薪资,
#     SUM(salary) AS 部门薪资总和
# FROM employees
# GROUP BY department_id, job_id;
#
# -- 分组筛选（HAVING，对聚合结果过滤）
# SELECT
#     department_id,
#     COUNT(*) AS 人数,
#     AVG(salary) AS 平均薪资
# FROM employees
# GROUP BY department_id
# HAVING COUNT(*) > 5           -- 人数超过5人的部门
#    AND AVG(salary) > 5000;     -- 且平均薪资超过5000
#
# -- WHERE vs HAVING 区别
# SELECT department_id, AVG(salary)
# FROM employees
# WHERE hire_date > '2020-01-01'    -- 先过滤原始数据
# GROUP BY department_id
# HAVING AVG(salary) > 6000;        -- 再过滤聚合结果


# 🔄 五、子查询（嵌套查询）
# 1. 标量子查询（返回单个值）
# -- 查询薪资高于平均工资的员工
# SELECT * FROM employees
# WHERE salary > (SELECT AVG(salary) FROM employees);
#
# -- 查询薪资最高的员工
# SELECT * FROM employees
# WHERE salary = (SELECT MAX(salary) FROM employees);

# 2. 行子查询（返回一行）
# -- 查询与员工101相同部门和职位的员工
# SELECT * FROM employees
# WHERE (department_id, job_id) = (
#     SELECT department_id, job_id
#     FROM employees
#     WHERE employee_id = 101
# );

# 3. 表子查询（返回多行，用于IN/EXISTS）
# -- IN：查询有员工的部门
# SELECT * FROM departments
# WHERE department_id IN (SELECT DISTINCT department_id FROM employees);
#
# -- EXISTS：查询有奖金的员工（比IN更高效）
# SELECT * FROM employees e
# WHERE EXISTS (
#     SELECT 1 FROM bonuses b
#     WHERE b.employee_id = e.employee_id
# );
#
# -- NOT EXISTS：查询没有员工的部门
# SELECT * FROM departments d
# WHERE NOT EXISTS (
#     SELECT 1 FROM employees e
#     WHERE e.department_id = d.department_id
# );

# # 4. 关联子查询（Correlated Subquery）
# -- 查询每个部门薪资最高的员工
# SELECT * FROM employees e1
# WHERE salary = (
#     SELECT MAX(salary)
#     FROM employees e2
#     WHERE e2.department_id = e1.department_id
# );

# 🪟 六、窗口函数（高级分析，强烈推荐掌握）
# 1. 排名函数
# -- 员工薪资排名（相同薪资同排名，后续跳跃）
# SELECT
#     employee_id,
#     first_name,
#     salary,
#     RANK() OVER (ORDER BY salary DESC) AS rank,
#     DENSE_RANK() OVER (ORDER BY salary DESC) AS dense_rank,  -- 不跳跃
#     ROW_NUMBER() OVER (ORDER BY salary DESC) AS row_num      -- 唯一序号
# FROM employees;
#
# -- 分组排名（各部门内排名）
# SELECT
#     employee_id,
#     department_id,
#     salary,
#     RANK() OVER (PARTITION BY department_id ORDER BY salary DESC) AS 部门内排名
# FROM employees;
# 2. 聚合窗口函数（滑动计算）
# -- 累计求和与移动平均
# SELECT
#     employee_id,
#     department_id,
#     salary,
#     SUM(salary) OVER (ORDER BY hire_date) AS 累计薪资支出,
#     AVG(salary) OVER (PARTITION BY department_id) AS 部门平均薪资,
#     SUM(salary) OVER (
#         PARTITION BY department_id
#         ORDER BY hire_date
#         ROWS BETWEEN 2 PRECEDING AND CURRENT ROW
#     ) AS 近3人薪资总和
# FROM employees;

# 3. 取值函数（取特定行数据）
# -- 取前后行数据（同比环比分析神器）
# SELECT
#     employee_id,
#     hire_date,
#     salary,
#     LAG(salary, 1) OVER (ORDER BY hire_date) AS 上一条薪资,
#     LEAD(salary, 1) OVER (ORDER BY hire_date) AS 下一条薪资,
#     salary - LAG(salary, 1) OVER (ORDER BY hire_date) AS 薪资增长,
#     FIRST_VALUE(salary) OVER (PARTITION BY department_id ORDER BY hire_date) AS 部门首批薪资,
#     LAST_VALUE(salary) OVER (
#         PARTITION BY department_id
#         ORDER BY hire_date
#         ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING
#     ) AS 部门最后薪资
# FROM employees;

# 4. 分箱函数（NTILE）
# -- 将员工按薪资分为4组（用于绩效评级）
# SELECT
#     employee_id,
#     salary,
#     NTILE(4) OVER (ORDER BY salary DESC) AS 薪资四分位
# FROM employees;

# ✏️ 七、数据操作（增删改）
# 1. 插入数据（INSERT）
# -- 插入单条
# INSERT INTO employees (employee_id, first_name, last_name, email, hire_date, job_id, salary)
# VALUES (207, 'John', 'Doe', 'jdoe', '2024-01-15', 'IT_PROG', 8000);
#
# -- 插入多条
# INSERT INTO employees (employee_id, first_name, last_name, email, job_id, salary)
# VALUES
#     (208, 'Jane', 'Smith', 'jsmith', 'SA_REP', 7500),
#     (209, 'Bob', 'Johnson', 'bjohnson', 'SA_REP', 7200);
#
# -- 插入查询结果（数据迁移常用）
# INSERT INTO employees_backup
# SELECT * FROM employees WHERE hire_date < '2020-01-01';
#
# -- 存在则更新，不存在则插入（MySQL）
# INSERT INTO employees (id, name, salary)
# VALUES (1, '张三', 5000)
# ON DUPLICATE KEY UPDATE salary = VALUES(salary);
#
# -- UPSERT（PostgreSQL）
# INSERT INTO employees (id, name, salary)
# VALUES (1, '张三', 5000)
# ON CONFLICT (id) DO UPDATE SET salary = EXCLUDED.salary;


# 2. 更新数据（UPDATE）
# -- 简单更新
# UPDATE employees SET salary = salary * 1.1 WHERE department_id = 10;
#
# -- 多字段更新
# UPDATE employees
# SET
#     salary = salary * 1.05,
#     commission_pct = 0.2
# WHERE job_id = 'SA_REP';
#
# -- 关联更新（用另一张表的数据更新）
# UPDATE employees e
# JOIN departments d ON e.department_id = d.department_id
# SET e.salary = e.salary * 1.1
# WHERE d.location_id = 1700;
#
# -- 子查询更新
# UPDATE employees
# SET salary = (SELECT AVG(salary) FROM employees)
# WHERE employee_id = 999;

# 3. 删除数据（DELETE）
# -- 条件删除
# DELETE FROM employees WHERE employee_id = 999;
#
# -- 关联删除
# DELETE e FROM employees e
# JOIN departments d ON e.department_id = d.department_id
# WHERE d.department_name = 'Sales';
#
# -- 清空表（保留结构，重置自增ID）
# TRUNCATE TABLE temp_logs;
#
# -- 清空表（事务可回滚，记录日志，慢）
# DELETE FROM temp_logs;


# 4. 合并数据（MERGE/UPSERT）
# -- Oracle/SQL Server 的 MERGE 语句
# MERGE INTO target_table t
# USING source_table s ON t.id = s.id
# WHEN MATCHED THEN
#     UPDATE SET t.name = s.name, t.value = s.value
#     DELETE WHERE s.status = 'INACTIVE'  -- 匹配且状态为INACTIVE则删除
# WHEN NOT MATCHED THEN
#     INSERT (id, name, value) VALUES (s.id, s.name, s.value);


# 🏗️ 八、表结构操作（DDL）
# 1. 创建表（CREATE）
# -- 创建员工表（含约束）
# CREATE
# TABLE
# employees(
#     employee_id
# INT
# PRIMARY
# KEY
# AUTO_INCREMENT
# COMMENT
# '员工ID',
# first_name
# VARCHAR(50)
# NOT
# NULL
# COMMENT
# '名',
# last_name
# VARCHAR(50)
# NOT
# NULL
# COMMENT
# '姓',
# email
# VARCHAR(100)
# UNIQUE
# COMMENT
# '邮箱',
# phone
# VARCHAR(20),
# hire_date
# DATE
# NOT
# NULL
# COMMENT
# '入职日期',
# job_id
# VARCHAR(10)
# COMMENT
# '职位ID',
# salary
# DECIMAL(10, 2)
# CHECK(salary > 0)
# COMMENT
# '薪资',
# commission_pct
# DECIMAL(4, 2),
# manager_id
# INT
# COMMENT
# '上级ID',
# department_id
# INT
# COMMENT
# '部门ID',
# created_at
# TIMESTAMP
# DEFAULT
# CURRENT_TIMESTAMP
# COMMENT
# '创建时间',
# updated_at
# TIMESTAMP
# DEFAULT
# CURRENT_TIMESTAMP
# ON
# UPDATE
# CURRENT_TIMESTAMP,
#
# -- 外键约束
# CONSTRAINT
# fk_dept
# FOREIGN
# KEY(department_id)
# REFERENCES
# departments(department_id)
# ON
# DELETE
# SET
# NULL
# ON
# UPDATE
# CASCADE,
#
# CONSTRAINT
# fk_mgr
# FOREIGN
# KEY(manager_id)
# REFERENCES
# employees(employee_id)
# ) ENGINE = InnoDB
# DEFAULT
# CHARSET = utf8mb4
# COMMENT = '员工信息表';
#
# -- 创建索引
# CREATE
# INDEX
# idx_emp_name
# ON
# employees(last_name, first_name);
# CREATE
# INDEX
# idx_emp_dept_sal
# ON
# employees(department_id, salary);

# 2. 修改表（ALTER）
# -- 添加列
# ALTER TABLE employees ADD COLUMN age INT COMMENT '年龄';
#
# -- 修改列
# ALTER TABLE employees MODIFY COLUMN salary DECIMAL(12,2);
# ALTER TABLE employees CHANGE COLUMN age age INT NOT NULL DEFAULT 0;
#
# -- 删除列
# ALTER TABLE employees DROP COLUMN age;
#
# -- 添加约束
# ALTER TABLE employees ADD CONSTRAINT chk_salary CHECK (salary > 0);
#
# -- 删除约束
# ALTER TABLE employees DROP CONSTRAINT chk_salary;
#
# -- 添加索引
# ALTER TABLE employees ADD INDEX idx_hire_date (hire_date);
#
# -- 删除索引
# ALTER TABLE employees DROP INDEX idx_hire_date;
#
# -- 重命名表
# ALTER TABLE employees RENAME TO staff;
# -- 或
# RENAME TABLE employees TO staff;

# 3. 删除表（DROP/TRUNCATE）
# -- 删除表（结构和数据全删）
# DROP TABLE IF EXISTS temp_data;
#
# -- 仅删除数据，保留结构（速度快，不可回滚）
# TRUNCATE TABLE temp_logs;

# 🔐 九、权限管理（DCL）
# -- 创建用户
# CREATE USER 'app_user'@'%' IDENTIFIED BY 'StrongPass123!';
#
# -- 授权
# GRANT SELECT, INSERT, UPDATE ON database_name.employees TO 'app_user'@'%';
# GRANT ALL PRIVILEGES ON database_name.* TO 'admin'@'localhost';
#
# -- 撤销权限
# REVOKE DELETE ON database_name.employees FROM 'app_user'@'%';
#
# -- 刷新权限
# FLUSH PRIVILEGES;
#
# -- 查看权限
# SHOW GRANTS FOR 'app_user'@'%';
#
# -- 删除用户
# DROP USER 'app_user'@'%';

# 🧩 十、实用技巧与高频场景
# 1. 行转列/列转行
# -- 行转列（CASE WHEN 方式）
# SELECT
#     department_id,
#     SUM(CASE WHEN job_id = 'IT_PROG' THEN salary END) AS IT薪资,
#     SUM(CASE WHEN job_id = 'SA_REP' THEN salary END) AS 销售薪资,
#     SUM(CASE WHEN job_id = 'AD_VP' THEN salary END) AS VP薪资
# FROM employees
# GROUP BY department_id;
#
# -- 行转列（PIVOT - SQL Server/Oracle）
# SELECT * FROM (
#     SELECT department_id, job_id, salary FROM employees
# ) PIVOT (
#     SUM(salary) FOR job_id IN ('IT_PROG', 'SA_REP', 'AD_VP')
# );
#
# -- 列转行（UNPIVOT）
# SELECT department_id, job_type, amount
# FROM sales_data
# UNPIVOT (amount FOR job_type IN (q1_sales, q2_sales, q3_sales, q4_sales));

# 2. 递归查询（树形结构）
# -- MySQL
# 8.0 + / PostgreSQL / SQL
# Server
# 的
# CTE
# 递归
# WITH
# RECURSIVE
# subordinates
# AS(
#     -- 锚成员：找到起始员工
# SELECT
# employee_id, first_name, manager_id, 0
# AS
# level
# FROM
# employees
# WHERE
# employee_id = 100 - - 从CEO开始
#
# UNION
# ALL
#
# - - 递归成员：找到下属
# SELECT
# e.employee_id, e.first_name, e.manager_id, s.level + 1
# FROM
# employees
# e
# INNER
# JOIN
# subordinates
# s
# ON
# e.manager_id = s.employee_id
# )
# SELECT * FROM
# subordinates;
#
# -- Oracle
# 的
# CONNECT
# BY
# SELECT
# employee_id, first_name, level
# FROM
# employees
# START
# WITH
# manager_id
# IS
# NULL - - 从根节点开始
# CONNECT
# BY
# PRIOR
# employee_id = manager_id;

# 3. 去重保留最新记录
# -- 删除重复记录，保留ID最大的
# DELETE t1 FROM users t1
# INNER JOIN users t2
# WHERE t1.id < t2.id
#   AND t1.email = t2.email;
#
# -- 或使用窗口函数
# DELETE FROM users
# WHERE id IN (
#     SELECT id FROM (
#         SELECT id, ROW_NUMBER() OVER (PARTITION BY email ORDER BY created_at DESC) AS rn
#         FROM users
#     ) t WHERE rn > 1
# );
# 4. 批量更新/插入优化
# -- 批量插入（比单条快10倍以上）
# INSERT INTO logs (level, message, created_at) VALUES
# ('INFO', 'System started', NOW()),
# ('WARN', 'High memory usage', NOW()),
# ('ERROR', 'Connection failed', NOW());
#
# -- 替换 INTO（MySQL，存在则删除再插入）
# REPLACE INTO users (id, name, email) VALUES (1, '张三', 'zhangsan@example.com');
#
# -- 插入忽略（存在则跳过）
# INSERT IGNORE INTO users (id, name) VALUES (1, '张三');
# 5. 日期时间处理
# -- MySQL 日期函数
# SELECT
#     CURDATE(),                    -- 当前日期
#     NOW(),                        -- 当前时间
#     DATE_FORMAT(hire_date, '%Y-%m') AS 年月,
#     DATEDIFF(CURDATE(), hire_date) AS 入职天数,
#     DATE_ADD(hire_date, INTERVAL 1 YEAR) AS 满一年日期,
#     YEAR(hire_date),              -- 提取年份
#     QUARTER(hire_date),           -- 提取季度
#     LAST_DAY(hire_date)           -- 当月最后一天
# FROM employees;
#
# -- 查询本月数据
# SELECT * FROM orders
# WHERE created_at >= DATE_FORMAT(CURDATE(), '%Y-%m-01')
#   AND created_at < DATE_FORMAT(DATE_ADD(CURDATE(), INTERVAL 1 MONTH), '%Y-%m-01');
#
# -- 查询近7天数据
# SELECT * FROM orders WHERE created_at >= DATE_SUB(CURDATE(), INTERVAL 7 DAY);
# 6. 字符串处理
# -- 常用字符串函数
# SELECT
#     CONCAT(first_name, ' ', last_name) AS full_name,  -- 拼接
#     SUBSTRING(phone, 1, 3) AS 区号,                    -- 截取
#     REPLACE(email, '@old.com', '@new.com'),            -- 替换
#     UPPER(last_name),                                  -- 大写
#     TRIM(name),                                        -- 去空格
#     LENGTH(name),                                      -- 长度
#     INSTR(email, '@'),                                 -- 查找位置
#     IFNULL(commission_pct, 0)                          -- 空值处理
# FROM employees;

# 📋 十一、性能优化必备

# -- MySQL
# EXPLAIN SELECT * FROM employees WHERE department_id = 10;
#
# 1. 查看执行计划
# -- 详细分析
# EXPLAIN ANALYZE SELECT * FROM employees WHERE department_id = 10;
#
# -- SQL Server
# SET SHOWPLAN_ALL ON;
# SELECT * FROM employees WHERE department_id = 10;
# 2. 索引优化提示
# -- 强制使用索引（不推荐常规使用）
# SELECT * FROM employees USE INDEX (idx_dept) WHERE department_id = 10;
#
# -- 覆盖索引（查询字段都在索引中，不回表）
# SELECT department_id, COUNT(*) FROM employees GROUP BY department_id;
# -- 只需 idx_dept 索引即可，无需访问数据行
#
# -- 最左前缀原则
# -- 索引 (a, b, c) 可以支持 a / a,b / a,b,c 的查询
# 3. 慢查询排查
# -- MySQL 开启慢查询日志
# SET GLOBAL slow_query_log = 'ON';
# SET GLOBAL long_query_time = 2;  -- 超过2秒记录
#
# -- 查看慢查询
# SELECT * FROM mysql.slow_log ORDER BY start_time DESC LIMIT 10;


# 数据库