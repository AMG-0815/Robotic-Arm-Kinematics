import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider

L1 = 1.0
L2 = 1.0

t1 = np.radians(45)
t2 = np.radians(30)

x_tip = L1 * np.cos(t1) + L2 * np.cos(t1 + t2)
y_tip = L1 * np.sin(t1) + L2 * np.sin(t1 + t2)

x_j1 = L1 * np.cos(t1)
y_j1 = L1 * np.sin(t1)

fig, ax = plt.subplots()
plt.subplots_adjust(bottom=0.25)
ax.set_xlim(-2.5, 2.5)
ax.set_ylim(-2.5, 2.5)
ax.set_aspect('equal')
ax.grid(True)

arm_line, = ax.plot([0, x_j1, x_tip], [0, y_j1, y_tip], 'o-', lw=3, markersize=8)

ax_t1 = plt.axes([0.2, 0.12, 0.6, 0.03])
ax_t2 = plt.axes([0.2, 0.06, 0.6, 0.03])
s_t1 = Slider(ax_t1, 'θ1 (deg)', -180, 180, valinit=45)
s_t2 = Slider(ax_t2, 'θ2 (deg)', -180, 180, valinit=30)

def update(val):
    t1 = np.radians(s_t1.val)
    t2 = np.radians(s_t2.val)
    x_j1 = L1 * np.cos(t1)
    y_j1 = L1 * np.sin(t1)
    x_tip = L1 * np.cos(t1) + L2 * np.cos(t1 + t2)
    y_tip = L1 * np.sin(t1) + L2 * np.sin(t1 + t2)
    arm_line.set_data([0, x_j1, x_tip], [0, y_j1, y_tip])
    fig.canvas.draw_idle()

s_t1.on_changed(update)
s_t2.on_changed(update)

plt.show()