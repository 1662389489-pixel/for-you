import tkinter as tk
import random
import threading
import time
def show_warm_tip():
    window=tk.Tk()
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()
    window_width = 250
    window_height = 60
    x = random.randrange(0, screen_width - window_width)
    y = random.randrange(0, screen_height - window_height)
    window.title('温馨提示')
    window.geometry(f"{window_width}x{window_height}+{x}+{y}")
    tips = [
        '乖乖，多喝水哦~', '乖乖，你是最棒的', '乖乖，每天都要元气满满',
        '乖乖，记得吃水果', '乖乖，保持好心情', '乖乖，好好爱自己',
        '乖乖，我想你了','乖乖，天天开心哦','乖乖，你是最美的'
        '梦想成真', '乖乖，期待下一次见面', '乖乖，天天开心',
        '顺顺利利', '乖乖，早点休息', '愿所有烦恼都消失',
        '别熬夜', '今天过得开心嘛', '天冷了，多穿衣服'
        '乖乖我爱你','乖乖我爱你','乖乖我爱你','乖乖我爱你',
        '乖乖我爱你','乖乖我爱你','乖乖我爱你','乖乖我爱你',
        '乖乖我爱你','乖乖我爱你','乖乖我爱你','乖乖我爱你',
        '乖乖我爱你','乖乖我爱你','乖乖我爱你','乖乖我爱你','乖乖我爱你'
    ]
    tip = random.choice(tips)
    bg_colors = [
        'lightpink', 'skyblue', 'lightgreen',
        'lavender',
        'lightyellow', 'plum', 'coral', 'bisque',
        'aquamarine',
        'mistyrose', 'honeydew',
        'lavenderblush', 'oldlace'
    ]
    bg = random.choice(bg_colors)
    tk.Label(
        window,
        text=tip,
        bg=bg,
        font=('微软雅黑', 16),
        width=30,
        height=3
    ).pack()
    window.attributes('-topmost', True)
    window.mainloop()
threads = []
for i in range(int(131.4)):
    t = threading.Thread(target=show_warm_tip)
    threads.append(t)
    time.sleep(0.00520)
    threads[i].start()

