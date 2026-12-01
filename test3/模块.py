'''
Author: duzerui
Date: 2026-11-16 11:22:52
LastEditors: Please set LastEditors
LastEditTime: 2026-11-27 13:44:10
Description: 模块
'''
import math
from math import pi
import mokuai
print(math)
print(math.pi)
print(dir(math))
print(math.__al__)
print('======',list((n for n in dir(math) if not n.startswith('_'))))
print(pi)
print(math.pow(2, 8))
print(mokuai.add(100, 200))
print(dir(mokuai))
print(math.fmax)
print("",math.__doc__)
# help(math.atan2)