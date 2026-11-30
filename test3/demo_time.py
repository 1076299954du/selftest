'''
Author: duzerui
Date: 2026-11-30 17:51:46
LastEditors: duzerui
LastEditTime: 2026-11-30 17:58:32
Description: time 模块
'''
import time

# ① time.time()：当前时间戳（秒，浮点），从 1970-01-01 起算
t = time.time()
print("① 当前时间戳:", t, type(t).__name__)

# ② time.perf_counter()：高精度计时器，适合测一小段代码的耗时
start = time.perf_counter()
sum(range(1000000))          # 用求和循环模拟一段耗时代码
end = time.perf_counter()
print("② perf_counter 耗时:", end - start, "秒")

# ③ time.process_time()：进程 CPU 占用时间，不含 sleep / IO 等待
start_cpu = time.process_time()
sum(range(1000000))
end_cpu = time.process_time()
print("③ process_time CPU 耗时:", end_cpu - start_cpu, "秒")

# ④ time.localtime()：时间戳 → 本地结构化时间（struct_time）
lt = time.localtime()
print("④ 本地结构化时间:", lt)
print("   年/月/日:", lt.tm_year, lt.tm_mon, lt.tm_mday)

# ⑤ time.gmtime()：时间戳 → UTC 结构化时间（比北京时间晚 8 小时）
gt = time.gmtime()
print("⑤ UTC 结构化时间:", gt)

# ⑥ time.mktime()：结构化时间 → 时间戳（localtime 的逆操作）
ts = time.mktime(lt)
print("⑥ mktime 转回时间戳:", ts)
print("   与原始时间戳相差:", ts - t, "秒（同一分钟内换算正常）")

# ⑦ time.strftime()：结构化时间 → 格式化字符串
s = time.strftime("%Y-%m-%d %H:%M:%S", lt)
print("⑦ 格式化后的时间字符串:", s)
print("   星期:", time.strftime("%A", lt))

# ⑧ time.strptime()：字符串 → 结构化时间（strftime 的逆操作）
st = time.strptime("2026-11-30", "%Y-%m-%d")
print("⑧ 解析后的结构化时间:", st)
print("   取出年月日:", st.tm_year, st.tm_mon, st.tm_mday)

# ⑨ time.sleep()：程序暂停（支持小数）
print("⑨ sleep 前:", time.strftime("%H:%M:%S", time.localtime()))
time.sleep(1)                # 暂停 1 秒
print("   sleep 后:", time.strftime("%H:%M:%S", time.localtime()))
