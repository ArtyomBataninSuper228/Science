from math import *

from matplotlib import pyplot as plt

c  = 725680.17*10**(-12)
R = 2247


def get_R(omega):
    phi = atan(omega *c*R)
    A = sqrt(2)*omega/sqrt((omega**2*R**2+c**2))
    return A, phi
F = []
A = []
Ai = []

f = open("data.txt")
f.readline()

for line in f:
    f, a, ax = map(float, line.split())
    ma = sqrt(a**2+ax**2)
    F.append(f)
    Ai.append(atan(ax/a)+pi/2)
    A.append(get_R(f*pi*2)[1])
plt.plot(F, A)
plt.plot(F, Ai)
plt.show()