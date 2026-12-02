'''
Author: duzerui
Date: 2026-11-30 19:27:19
LastEditors: duzerui
LastEditTime: 2026-12-02 15:47:50
Description: 图形界面学习
https://cloud.tencent.com/developer/article/2586995
'''

import tkinter as tk

# 创建主窗口
root = tk.Tk()
# 设置窗口标题
root.title("我的第一个Tkinter应用")
# 设置窗口大小
root.geometry("800x600")
# 设置窗口是否可调整大小（width, height）
root.resizable(True, True)
# 设置窗口图标（在Windows系统上有效）
# 创建一个文本标签
text_label = tk.Label(root, text="欢迎来到Tkinter世界！", font=("Arial", 16))
text_label.pack(pady=20)

# 创建一个带背景色和前景色的标签
color_label = tk.Label(root, text="彩色标签", bg="blue", fg="white", font=("Arial", 14))
color_label.pack(pady=10)

# 创建一个多行文本标签
multiline_label = tk.Label(root, text="这是一个\n多行文本标签", justify="center", font=("Arial", 12))
multiline_label.pack(pady=10)


root.title("按钮示例")
# 启动主事件循环

root.mainloop()


