from vpython import *

# 建立一個球體
ball = sphere(pos=vector(-1, 0, 0), radius=0.5, color=color.red)

# 變數設定
x = -5  # 初始位置
vx = 5  # 初始速度
dt = 0.01  # 時間間隔

# 迴圈來更新球體的位置
while True:
    rate(100)  # 控制迴圈的執行速度，確保動畫流暢
    
    # 更新位置
    x = x + vx * dt
    
    # 更新球體物件的位置
    ball.pos = vector(x, 0, 0)
    
    # 讓球體在遇到牆壁時反彈
    if x > 5 or x < -5:
        vx = -vx
