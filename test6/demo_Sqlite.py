'''
Author: duzerui
Date: 2026-12-02 16:45:14
LastEditors: duzerui
LastEditTime: 2026-12-02 17:06:02
Description:sqlite学习
https://cloud.tencent.com/developer/search/article?q=sqlite
'''
import sqlite3
from pathlib import Path

# 数据库文件固定在脚本所在目录，避免相对路径随工作目录变化
db_path = Path(__file__).resolve().parent / "test.db"
conn = sqlite3.connect(db_path)

#创建一个Cursor
cursor = conn.cursor()

#创建一个user表（表已存在则跳过，不会清空旧数据）
cursor.execute(
    'create table if not exists user (id varchar(20) primary key, name varchar(20))'
)

#插入一条记录：INSERT OR REPLACE + 参数化，重复运行不会撞主键
cursor.execute(
    "INSERT OR REPLACE INTO user(id, name) VALUES (?, ?)",
    ('1', 'yaohong')
)

#获取插入的条数
print ("受影响的行数",cursor.rowcount)

#关闭cursor
cursor.close()

#提交事务
conn.commit()

#关闭conn
conn.close()
print("执行完成")
