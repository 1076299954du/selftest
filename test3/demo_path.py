'''
Author: duzerui
Date: 2026-11-30 14:41:59
LastEditors: duzerui
LastEditTime: 2026-11-30 15:31:26
Description: 文件功能描述
'''
from pathlib import Path
r = Path("data/report.txt") # `path` 重载了 `/` 运算符，直接用斜杠拼路径，**不用手动加 `\` 或 `/`**，跨系统不会出错。
print('/ 符号跨系统的处理',r)

p = Path("C:/Users/Admin/Documents/note.txt")
 #1 path的常用属性
"""属性	含义	结果
.name	文件名（含后缀）	note.txt
.stem	文件名（不含后缀）	note
.suffix	文件后缀	.txt
.suffixes	所有后缀列表	['.txt']
.parent	上一级目录	C:/Users/Admin/Documents
.parts	路径拆分元组	('C:\\', 'Users', 'Admin', 'Documents', 'note.txt')"""
print(p.name)
print(p.stem)      
print(p.suffix)  
print(p.parent)
# 2 path 的判断与查询方法
print(p.exists())   # 文件或目录是否存在 → True / False
print(p.is_file()  )   # 是否是文件
print(p.is_dir())    # 是否是目录
print(p.is_absolute()) # 是否是绝对路径
p.resolve()     # 转为绝对路径（含符号链接解析）

# 3 遍历目录
# iterdir()：列出目录下的直接子项
# glob()按模式匹配文件
# glob()：递归匹配所有层级

# 4 文件读写方法



# 5 文件与目录操作
"""
方法	作用
p.mkdir(parents=True, exist_ok=True)	创建目录；parents 连带建父目录，exist_ok 已存在不报错
p.unlink()	删除文件
p.rmdir()	删除空目录
p.rename(目标路径)	重命名 / 移动文件
p.replace(目标路径)	强制覆盖式重命名
p.copy（需 shutil）	复制文件"""



# 6 相对路径转换