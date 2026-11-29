from matplotlib import pyplot as plt
from integral import *
data = []
f = open('resistance', 'r')
f.readline()

L = []
R = []
DR = []
for line in f.readlines():
    l, n, r = map(float, line.split())
    r *= n
    L.append(l)
    R.append(r)
    if r < 10**(-3):
        DR.append(r/20)
    else:
        DR.append(r/100)
    print(fr"{int(l*100)} & {round(r*1000, 3)} & {round(DR[-1]*1000, 3)} \\ \hline")
f.close()
df = open('diametr', 'r')
df.readline()
Ld = []
D = []
for i in df.readlines():
    l, d = list(map(float, i.split()))
    D.append(d)
    Ld.append(l)
df.close()
d = median(D)
dd = dispersion(D)**0.5/(len(D)-1)**0.5 + 0.01/1000/d + d/100

L1 = []
R1 = []
l = 0
dl = 0.01
k = max(R)/max(L)
def Xi_2(r_l):
    Xi_2 = 0
    for i in range(len(R)):
        Xi_2 += (R[i] - r_l[0] * L[i])**2/(DR[i]**2)
    return Xi_2
start = np.array([0], dtype = np.float64)
Xi = get_min(Xi_2, start, 1/1000)
mn = Xi[0]
dmn = Xi[1]/mn[0]
xi_2 = Xi_2(mn)
print(mn[0]* 1000, k * 1000, (mn[0]-k)*1000, Xi_2(mn), dmn*mn[0] * 1000, 1000,)
dro = (dmn**2 + 4*dd**2)**0.5
ro = mn[0]*pi*(d/2)**2
print(fr"{ro*10**8} +- {dro * ro * 10**8} 10^-8", dro*100, dmn, dd)

while l <= max(L) + dl:
    L1.append(l)
    R1.append(mn[0]*l)
    l += dl
plt.figure(figsize=(16,9))
#plt.plot(L, R, color = "orange")
R = np.array(R)
R1 = np.array(R1)
DR = np.array(DR)
DR *= 1000
R *= 1000
R1 *= 1000
plt.errorbar(L, R, yerr = DR, xerr = 1*10**(-3), fmt = ".", color = "r", label = "Измеренные значения")
m = "{-3}"
plt.plot(L1, R1, color = "g", label = fr"$R = {round(k*1000, 2)}\cdot 10^{m} \cdot L$")
plt.grid()
plt.xlabel("L, м")
plt.ylabel("R, мОм")
plt.legend()
plt.savefig("resistance.png", dpi = 600)
#plt.show()




