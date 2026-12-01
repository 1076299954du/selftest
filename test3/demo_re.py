'''
Author: duzerui
Date: 2026-11-30 20:42:47
LastEditors: duzerui
LastEditTime: 2026-11-30 20:42:47
Description: re 正则表达式模块常用方法与示例
'''
import re

# ========== 一、re 模块常用方法 ==========

# ① re.match()：只从字符串【开头】匹配，开头不符合就返回 None
m = re.match(r"hello", "hello world")
print("① match 是否匹配:", bool(m))
print("   match.group():", m.group())          # hello（没匹配到时调用 group 会报错）

# ② re.search()：在【整个字符串】中搜索第一个匹配，找到返回 Match 对象
m = re.search(r"world", "hello world")
print("② search 结果:", m.group())             # world

# ③ re.findall()：返回所有匹配内容的【字符串列表】（最常用）
nums = re.findall(r"\d+", "a1 b22 c333")
print("③ findall 提取数字:", nums)             # ['1', '22', '333']

# ④ re.finditer()：返回所有匹配的【迭代器】，每个元素是 Match 对象，可获取位置
for item in re.finditer(r"\d+", "a1 b22 c333"):
    print("④ finditer:", item.group(), item.span())   # 内容 + (开始, 结束) 位置

# ⑤ re.fullmatch()：要求【整个字符串】完全符合正则
print("⑤ fullmatch('123'):", re.fullmatch(r"\d{3}", "123"))     # 匹配成功
print("   fullmatch('1234'):", re.fullmatch(r"\d{3}", "1234"))   # None

# ⑥ re.sub()：替换匹配到的内容，返回替换后的新字符串
s = re.sub(r"\d+", "X", "a1 b22 c333")
print("⑥ sub 替换:", s)                        # aX bX cX

# ⑦ re.subn()：与 sub 相同，但额外返回替换次数（元组）
s2, n = re.subn(r"\d+", "X", "a1 b22 c333")
print("⑦ subn 替换:", s2, "替换次数:", n)       # aX bX cX 3

# ⑧ re.split()：按正则【分割】字符串，返回列表
parts = re.split(r"\d+", "a1b22c")
print("⑧ split 分割:", parts)                  # ['a', 'b', 'c']

# ⑨ re.compile()：把正则【预编译】成 Pattern 对象，适合多次重复使用
pattern = re.compile(r"\d+")
print("⑨ compile 后 findall:", pattern.findall("x11 y22"))            # ['11', '22']
print("   compile 后 search:", pattern.search("x11 y22").group())     # 11

# ⑩ re.escape()：把字符串中的特殊字符转义，当作普通文本来匹配
print("⑩ escape('a.b+c'):", re.escape("a.b+c"))  # a\.b\+c

# ========== 二、Match 对象的常用方法 ==========
m = re.search(r"(\w+)@(\w+)\.com", "邮箱: tom@example.com")
print("二、Match 对象方法")
print("   group(0) 完整匹配:", m.group(0))      # tom@example.com
print("   group(1) 第 1 个分组:", m.group(1))   # tom
print("   group(2) 第 2 个分组:", m.group(2))   # example
print("   groups() 所有分组:", m.groups())      # ('tom', 'example')
print("   start()/end()/span():", m.start(), m.end(), m.span())

# ========== 三、常用标志位 flags ==========
print("三、常用标志位")
# re.I / IGNORECASE：忽略大小写
print("   IGNORECASE:", re.findall(r"abc", "AbC abc", re.I))      # ['AbC', 'abc']
# re.M / MULTILINE：让 ^ 和 $ 匹配每一行的开头和结尾
print("   MULTILINE:", re.findall(r"^\w+", "one\ntwo", re.M))     # ['one', 'two']
# re.S / DOTALL：让 . 能匹配包括换行符在内的所有字符
print("   DOTALL:", re.findall(r"a.b", "a\nb", re.S))             # ['a\nb']

# ========== 四、常用元字符 / 量词速查示例 ==========
# . 任意字符(除换行)  \d 数字  \w 字母数字下划线  \s 空白
# ^ 行首  $ 行尾  * 0 次或多次  + 1 次或多次  ? 0 次或 1 次
# {n} 恰好 n 次  {n,} 至少 n 次  {n,m} n 到 m 次  [] 字符集  | 或  () 分组
print("四、元字符 / 量词示例")
print(r"   \d{3}-\d{4} 匹配电话:", re.findall(r"\d{3}-\d{4}", "电话 123-4567"))  # ['123-4567']
print("   [A-Z]+ 匹配大写字母:", re.findall(r"[A-Z]+", "abc DEF ghi"))           # ['DEF']
print("   cat|dog 表示或:", re.findall(r"cat|dog", "cat and dog"))                # ['cat', 'dog']
