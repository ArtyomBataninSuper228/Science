import random

import matplotlib.pyplot as plt

from integral import *
from random import *

f = open("mydata.txt")
U = []
N1 = []
S1 = []
N2 = []
S2 = []
n = 50
for line in f:
    u, n1, n2, s1, s2 = list(map(float, line.split()))
    U.append(u)
    N1.append(n1)
    S1.append(s1)
    N2.append(n2)
    S2.append(s2 )
    print(fr"{round(u, 2)} & {round(n1, 2)} & {round(n2, 2)} & {round(s1, 2)} & {round(s2, 2)} \\ \hline ")
plt.plot(U, N1, label="С образцом")
plt.plot(U, N2, label="Темновой ток")
plt.grid(True)
plt.xlabel("Напряжение на ФЭУ, КВ")
plt.ylabel("Кол-во событий")
plt.legend()
plt.savefig("mydark.png", dpi=600)