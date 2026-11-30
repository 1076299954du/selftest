'''
Author: duzerui
Date: 2026-11-30 14:41:59
LastEditors: duzerui
LastEditTime: 2026-11-30 17:52:16
Description: path 模块
'''
from pathlib import Path
# 路径拼接
r = Path("data/report.txt") # `path` 重载了 `/` 运算符，直接用斜杠拼路径，**不用手动加 `\` 或 `/`**，跨系统不会出错。
print('/ 符号跨系统的处理',r)

p = Path("C:/Users/Administrator/selftest/test3")
 #1 path的常用属性（取路径的各部分）
"""属性	含义	结果
.name	文件名（含后缀）	note.txt
.stem	文件名（不含后缀）	note
.suffix	文件后缀	.txt
.suffixes	所有后缀列表	['.txt']
.parent	上一级目录	C:/Users/Admin/Documents
.parts	路径拆分元组	('C://', 'Users', 'Admin', 'Documents', 'note.txt')"""
print(p.name)
print(p.stem)      
print(p.suffix)  
print(p.parent)
# 2 path 的判断与查询方法
print(p.exists())   # 文件或目录是否存在 → True / False
print(p.is_file()  )   # 是否是文件
print(p.is_dir())    # 是否是目录
print(p.is_absolute()) # 是否是绝对路径
print(p.resolve())     # 转为绝对路径（含符号链接解析）

# 3 遍历目录
# iterdir()：列出目录下的直接子项
# glob()按模式匹配文件
# rglob()：递归匹配所有层级
print("ddddddddddddd")
for item in Path(p).iterdir():
    print(item.name)
print("ddddddddddddd")   
for f in Path(p).glob("*.txt"):
    print(f.name)
print("ddddddddddddd")
for f in Path(p).rglob("*.py"):
    print(f)

# 4 文件读写方法

# p1 = Path(__file__).resolve().parent / "a.txt"  # __file__ 是当前脚本路径，resolve() 转绝对路径，parent 取脚本所在目录#
p1 = p / "a.txt" 
text = p1.read_text(encoding="utf-8")
print("读到的内容：", repr(text))
Path(p1).write_text("hello",encoding="utf-8")
out = p / "a_copy.txt"
out.write_text("hello", encoding="utf-8")
print("写入后：", repr(out.read_text(encoding="utf-8")))

# 5 文件与目录操作
"""
方法	作用
p.mkdir(parents=True, exist_ok=True)	创建目录；parents 连带建父目录，exist_ok 已存在不报错
p.unlink()	删除文件
p.rmdir()	删除空目录
p.rename(目标路径)	重命名 / 移动文件
p.replace(目标路径)	强制覆盖式重命名
p.copy（需 shutil）	复制文件"""

# 依次对应的代码例子
import shutil

# 用独立的练习目录，避免误删前面的 a.txt / a_copy.txt
workdir = Path(__file__).resolve().parent / "demo_ops"
if workdir.exists():
    shutil.rmtree(workdir)   # 清掉上次运行留下的练习目录，保证可重复运行

# ① mkdir：parents=True 连父目录一起建，exist_ok=True 已存在不报错
nested = workdir / "level1" / "level2"
nested.mkdir(parents=True, exist_ok=True)
nested.mkdir(parents=True, exist_ok=True)   # 再建一次不会报错
print("① mkdir:", nested, "存在?", nested.exists())

# 准备两个测试文件
src = workdir / "src.txt"
src.write_text("源文件的内容", encoding="utf-8")
dst = workdir / "dst.txt"
dst.write_text("目标文件旧内容", encoding="utf-8")

# ② unlink：删除文件
tmp = workdir / "tmp.txt"
tmp.write_text("待删除", encoding="utf-8")
tmp.unlink()
print("② unlink 后 tmp.txt 存在?", tmp.exists())

# ③ rmdir：只能删空目录；目录非空会报错
empty = workdir / "empty_dir"
empty.mkdir()
empty.rmdir()
print("③ rmdir 删空目录后存在?", empty.exists())
try:
    (workdir / "level1").rmdir()   # level1 里还有 level2，非空
except OSError:
    print("③ rmdir 删非空目录 → 报错（正常现象）")

# ④ rename：重命名 / 移动文件
renamed = workdir / "renamed.txt"
src.rename(renamed)
print("④ rename 后:", renamed.name, "内容:", renamed.read_text(encoding="utf-8"))

# ⑤ replace：强制覆盖式重命名，目标已存在也直接覆盖
renamed.replace(dst)
print("⑤ replace 后 dst.txt 内容:", dst.read_text(encoding="utf-8"))

# ⑥ copy：Path 本身没有 copy 方法，需要 shutil
backup = workdir / "dst_copy.txt"
shutil.copy2(dst, backup)      # copy2 会保留修改时间等元数据
print("⑥ copy 后 dst_copy.txt 内容:", backup.read_text(encoding="utf-8"))


# 6 相对路径转换 —— 相对路径与绝对路径互转
import os

base_dir = Path(__file__).resolve().parent   # 脚本所在目录（绝对路径）

# ① 相对 → 绝对：resolve() 基于「当前工作目录」解析，所以结果依赖从哪启动
rel = Path("demo_ops/dst.txt")
print("① 相对路径:", rel)
print("   resolve() →", rel.resolve())

# ② 绝对 → 相对：relative_to(base) 要求目标必须在 base 之下
abs_file = workdir / "dst.txt"              # 绝对路径
print("② 绝对路径:", abs_file)
print("   relative_to(workdir) →", abs_file.relative_to(workdir))
print("   relative_to(base_dir) →", abs_file.relative_to(base_dir))

# ③ relative_to 的限制：目标不在基准目录下会抛 ValueError
try:
    print(abs_file.relative_to(Path("C:/Windows")))
except ValueError:
    print("③ relative_to 目标不在基准下 → ValueError（正常现象）")

# ④ os.path.relpath 更灵活：能算出带 .. 的相对路径
print("④ os.path.relpath(abs_file, base_dir) →",
      os.path.relpath(abs_file, base_dir))
print("   os.path.relpath(base_dir, abs_file) →",
      os.path.relpath(base_dir, abs_file))    # 会出现 ..

# ⑤ is_relative_to()：判断某路径是否位于某目录之下
print("⑤ dst.txt 在 workdir 下?", abs_file.is_relative_to(workdir))
print("   dst.txt 在 C:/Windows 下?", abs_file.is_relative_to(Path("C:/Windows")))