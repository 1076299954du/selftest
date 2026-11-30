'''
Author: duzerui
Date: 2026-11-30 19:27:19
LastEditors: duzerui
LastEditTime: 2026-11-30 19:27:22
Description: 图形界面学习
'''
import tkinter as tk

def on_click():
    label.config(text=f"你好，{entry.get()}")

root = tk.Tk()
root.title("第一个窗口")

entry = tk.Entry(root)
entry.pack()

button = tk.Button(root, text="点我", command=on_click)
button.pack()

label = tk.Label(root, text="等待输入")
label.pack()

root.mainloop()
