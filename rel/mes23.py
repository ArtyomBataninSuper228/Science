import numpy as np
from matplotlib import pyplot as plt
pi = np.pi
k = 10**8
g = 9.8
phi = pi/20
x = np.array([0, 0, 0], dtype=np.float64)
x[0] = np.sin(phi)
x[1] = -np.cos(phi)
print(np.linalg.norm(x))
v = np.array([0, 0, 0], dtype=np.float64)
v[2] = (g/np.cos(phi))**0.5*np.sin(phi)
dt = 10**(-4)
toe = 10
t = 0
T = []
X = []
Y = []
Z = []
ABS = []
Vy = []

while t < toe:
    x += v*dt
    v -= k*x*(np.linalg.norm(x) - 1)*dt
    v[1] -= g*dt
    t += dt
    T.append(t)
    X.append(x[0])
    Y.append(x[1])
    Z.append(x[2])
    ABS.append((v[0]**2 + v[2]**2)**0.5)
    Vy.append(v[1])
plt.plot(T, X, label = "X")
plt.plot(T, Y, label="Y")
plt.plot(T, Z, label="Z")
#plt.plot(T, ABS, label="ABS")
#plt.plot(T, Vy, label="Vy")
plt.legend()
plt.show()

