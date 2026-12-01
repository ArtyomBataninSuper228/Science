u = 5.25
r = 10**6
dt = 25*10**-3
p = u**2/r
dE = dt*p
print(dE)
m = 0.005
l = 0.33
T = 0.093
V = l/T
E = m*V**2/2
ds = 0.5
s = 10
dt = 1/1000
t = 0.099
print(((ds/s)**2 + (dt/t)**2)**0.5*100)
print(dE/E, E)