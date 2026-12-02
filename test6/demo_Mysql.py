'''
Author: duzerui
Date: 2026-12-02 17:23:18
Description: MySQL 增删改查（CRUD）学习示例
依赖：pip install pymysql
'''
import pymysql

# ============ 连接配置（按你的实际情况修改）============
HOST = 'localhost'
PORT = 3306
USER = 'root'
PASSWORD = 'ruize'
DB_NAME = 'demo_db'

# ① 连接 MySQL（先不指定数据库，因为库可能还不存在）
conn = pymysql.connect(
    host=HOST, port=PORT, user=USER, password=PASSWORD,
    charset='utf8mb4'
)
cursor = conn.cursor()

# ② 创建数据库（如果不存在）
cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_NAME} DEFAULT CHARACTER SET utf8mb4")
print("① 数据库已就绪:", DB_NAME)

# ③ 切换到目标数据库
cursor.execute(f"USE {DB_NAME}")

# ④ 创建 Student 表（id 主键，自动递增）
cursor.execute("""
    CREATE TABLE IF NOT EXISTS Student (
        id   INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(50) NOT NULL,
        age  INT
    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
""")
print("② Student 表已就绪")

# ⑤ 增（CREATE）—— 用 REPLACE INTO，重复运行不会撞主键
cursor.executemany(
    "REPLACE INTO Student(id, name, age) VALUES (%s, %s, %s)",
    [(1, '张三', 18), (2, '李四', 20), (3, '王五', 22)]
)
print("③ 插入 3 条记录，受影响行数:", cursor.rowcount)

# ⑥ 查（READ）
cursor.execute("SELECT id, name, age FROM Student ORDER BY id")
print("④ 查询全部学生:")
for row in cursor.fetchall():
    print("  ", row)

# ⑦ 改（UPDATE）—— 把 id=2 的年龄改成 21
cursor.execute("UPDATE Student SET age = %s WHERE id = %s", (21, 2))
print("⑤ 更新 id=2 的年龄，受影响行数:", cursor.rowcount)

# ⑧ 删（DELETE）—— 删除 id=3
cursor.execute("DELETE FROM Student WHERE id = %s", (3,))
print("⑥ 删除 id=3，受影响行数:", cursor.rowcount)

# ⑨ 再查一次，确认改删结果
cursor.execute("SELECT id, name, age FROM Student ORDER BY id")
print("⑦ 增删改后的最终结果:")
for row in cursor.fetchall():
    print("  ", row)

# ⑩ 提交事务并关闭连接
conn.commit()
cursor.close()
conn.close()
print("执行完成")
