"""
Author: 杜泽瑞
Email: 1076299954@qq.com
Date: 2026-11-16 12:17:14
Description: 
"""
file = open('b.text', 'a')
# file.write('hello,world')
# print(file.readlines())
# print(file.read(2))
# print(file.readlines())
lst = ['java', 'python']
file.writelines(lst)
file.close()
