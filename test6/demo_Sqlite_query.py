'''
Author: duzerui
Date: 2026-12-02 17:08:14
Description: 查看 test.db 中的表结构和数据
'''
import sqlite3
from pathlib import Path

# 数据库固定在脚本所在目录
db_path = Path(__file__).resolve().parent / "test.db"
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# 1. 列出数据库中所有表
cursor.execute("select name from sqlite_master where type='table'")
print("数据库中的表:", [row[0] for row in cursor.fetchall()])

# 2. 查看 user 表结构（列信息）
print("\nuser 表结构:")
for row in cursor.execute("pragma table_info(user)").fetchall():
    print(row)   # (序号, 列名, 类型, 是否非空, 默认值, 是否主键)

# 3. 查看 user 表的全部数据
print("\nuser 表数据:")
cursor.execute("select id, name from user")
for row in cursor.fetchall():
    print(row)

cursor.close()
conn.close()
