import pylab as pl
from matplotlib.ticker import MultipleLocator
import matplotlib.patches as patches


def init(ax, width):
    ax.axis([0, width, 0, width])  # 设置坐标轴范围（正方形画布）
    # 设置主刻度间隔为1（方便对齐像素）
    majorLocator = MultipleLocator(1)
    ax.xaxis.set_major_locator(majorLocator)
    ax.yaxis.set_major_locator(majorLocator)
    ax.grid(True)  # 显示网格线，辅助观察坐标


def add_pixel(x, y, ax):
    """在坐标 (x,y) 处绘制蓝色正方形（模拟像素）和红色点"""
    x_rounded = round(x)
    y_rounded = round(y)
    # 绘制正方形：左下角坐标 (x-0.5, y-0.5)，宽高均为1（覆盖整数坐标点）
    ax.add_patch(patches.Rectangle((x_rounded - 0.5, y_rounded - 0.5), 1, 1, color='b', alpha=0.5))
    ax.plot(x_rounded, y_rounded, 'r.')  # 绘制红色点（标记像素中心）


if __name__ == '__main__':
    # 输入格式：x0,y0,x1,y1,画布边长（例如：1,1,5,3,6）
    x0, y0, x1, y1, w = map(int, input('输入直线两点和画布边长:').split(','))

    # 确保 x0 ≤ x1（统一水平方向迭代方向，简化逻辑）
    if x0 > x1:
        x0, x1 = x1, x0
        y0, y1 = y1, y0  # 交换y坐标，保持直线两端点对应

    # 创建画布和坐标轴（aspect='equal' 确保x/y轴比例一致，避免图形拉伸）
    bx = pl.subplot(111, aspect='equal', title='DDA 直线绘制算法')
    bx.plot([x0, x1], [y0, y1], '-k', linewidth=1)  # 绘制原始直线（黑色，参考用）
    init(bx, w)  # 初始化坐标轴和网格

    # 计算直线增量
    delta_x = x1 - x0  # 水平增量（非负，因为已交换x0/x1）
    delta_y = y1 - y0  # 垂直增量（可正可负，决定y的增减方向）

    # 处理垂直直线（delta_x=0，斜率无穷大）
    if delta_x == 0:
        # 垂直直线：y轴为迭代轴，x固定为x0
        step_y = 1 if delta_y > 0 else -1  # y的步长（向上为1，向下为-1）
        y = y0
        while True:
            if (step_y > 0 and y > y1) or (step_y < 0 and y < y1):
                break  # 迭代超出终点，停止
            add_pixel(x0, y, bx)
            y += step_y  # y按步长更新
    else:
        k = delta_y / delta_x  # 计算斜率
        x = x0
        y = y0

        # 情况1：|k| ≤ 1（水平方向变化快，x为迭代轴）
        if -1 <= k <= 1:
            while x <= x1:  # x从x0迭代到x1（因x0≤x1，无需判断方向）
                add_pixel(x, y, bx)
                x += 1  # x每次增1（主要步长）
                y += k  # y按斜率增量更新（核心：DDA的线性增量）
        # 情况2：k ≥ 1（垂直方向变化快，y为迭代轴，向上增长）
        elif k >= 1:
            while y <= y1:  # y从y0迭代到y1（y递增）
                add_pixel(x, y, bx)
                y += 1  # y每次增1（主要步长）
                x += 1 / k  # x按1/k增量更新（抵消斜率影响，保持直线方向）
        # 情况3：k ≤ -1（垂直方向变化快，y为迭代轴，向下增长）
        else:  # k < -1
            while y >= y1:  # y从y0迭代到y1（y递减）
                add_pixel(x, y, bx)
                y -= 1  # y每次减1（主要步长）
                x += 1 / k  # x按1/k增量更新（k为负，1/k为负，x递减）

    pl.show()  # 显示最终图形