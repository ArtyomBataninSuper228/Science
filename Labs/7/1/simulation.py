from integral import *
from integration_systems.G_sys import *




def simulate(s):
    sys = create_G_sys(0, 0, 5/1000, s)
    dt = 10 ** (-4)
    t = 0
    while sys[0, 0] > -0.8:
        sys = do_runge_kutta_classic_step(sys, get_diff, do_step, dt)
        t += dt
    return -2*sys[0, 0]/t**2

G = []
s = []
print(simulate(S))

ds = S/10
end = S*10
S = 0
while len(G) == 0 or G[-1] >= 9.29:
    G.append(simulate(S))
    s.append(S)
    S += ds
print((S/pi)**0.5*100)
plt.plot(s, G)
plt.show()