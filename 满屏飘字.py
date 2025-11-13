import tkinter as tk
import random
import threading
import time

# 主线程创建主窗口（必须在主线程）
root = tk.Tk()
root.withdraw()  # 隐藏主窗口，只显示提示窗口

def show_warm_tip():
    # 在主线程中创建顶级窗口（而不是新的Tk()）
    window = tk.Toplevel(root)  # 关联到主窗口root

    # 获取屏幕宽高
    screen_width = root.winfo_screenwidth()  # 修正：用winfo_screenwidth()获取屏幕宽度
    screen_height = root.winfo_screenheight()  # 修正：用winfo_screenheight()获取屏幕高度

    # 随机窗口位置（确保完全显示在屏幕内）
    window_width = 250
    window_height = 60  # 修正变量名拼写（原window_heigh少了t）
    x = random.randrange(0, screen_width - window_width)
    y = random.randrange(0, screen_height - window_height)

    # 设置窗口标题和大小位置
    window.title('温馨提示')
    window.geometry(f"{window_width}x{window_height}+{x}+{y}")

    # 文字提示
    tips = ['多喝水哦~', '保持微笑呀', '每天都要元气满满',
            '记得吃水果', '保持好心情', '好好爱自己', '我想你了',
            '梦想成真', '期待下一次见面', '金榜题名',  # 修正："金榜提名"→"金榜题名"
            '顺顺利利', '早点休息', '愿所有烦恼都消失',
            '别熬夜', '今天过得开心嘛',  # 修正："的"→"得"
            '天冷了，多穿衣服']
    tip = random.choice(tips)

    # 多样的背景颜色
    bg_colors = [
        'lightpink', 'skyblue', 'lightgreen', 'lavender',
        'lightyellow', 'plum', 'coral', 'bisque', 'aquamarine',
        'mistyrose', 'honeydew', 'lavenderblush', 'oldlace'
    ]
    bg = random.choice(bg_colors)

    # 创建标签并显示文字
    tk.Label(
        window,
        text=tip,
        bg=bg,
        font=('微软雅黑', 16),
        width=30,
        height=3
    ).pack()

    # 窗口置顶显示
    window.attributes('-topmost', True)

def start_threads():
    # 子线程只负责控制窗口弹出时机，不直接创建窗口
    for _ in range(150):  # 300个窗口可能太多，建议先测试10个
        # 通过主线程的after方法在主线程中创建窗口（确保线程安全）
        root.after(0, show_warm_tip)
        time.sleep(0.05)  # 控制弹出速度

# 启动子线程控制窗口弹出
thread = threading.Thread(target=start_threads)
thread.start()

# 主线程运行Tkinter事件循环
root.mainloop()