from math import *
from matplotlib import pyplot as plt
import matplotlib.patches as patches

L = 500
S = 500
l = 10
n = 0

W = 2
x = L/2
X = []
Y = []
E = []
fig, ax = plt.subplots()

while x > 0:
    dx = l*(S**2+x**2)**0.5/x

    n += 1
    Y.append(x -dx/2)
    E.append(dx/4)
    X.append(0)

    Y.append(-x + dx / 2)
    E.append(dx / 4)
    X.append(0)

    rect = patches.Rectangle(
        (-W/2, x),  # левый нижний угол (x, y)
        width=W,
        height=dx/2,
        linewidth=2,
        edgecolor="none",  # цвет границы
        facecolor="blue",  # цвет заливки (или "none" без заливки)
        alpha=1  # прозрачность
    )
    rect2 = patches.Rectangle(
        (-W / 2, -x - dx/2),  # левый нижний угол (x, y)
        width=W,
        height=dx / 2,
        linewidth=2,
        edgecolor="none",  # цвет границы
        facecolor="blue",  # цвет заливки (или "none" без заливки)
        alpha=1  # прозрачность
    )

    ax.add_patch(rect)
    ax.add_patch(rect2)

    x -= dx



X.append(S)
Y.append(0)
E.append(0)
plt.plot(S, 0, ".")
#plt.errorbar(X, Y, yerr = E, fmt='.')
#plt.show()
plt.xlim(-10, S*1.1)
plt.ylim(-L/2*1.1, L/2*1.1)
plt.show()


plt.savefig('theory.png', dpi = 300)



