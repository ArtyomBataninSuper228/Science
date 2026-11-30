from matplotlib import pyplot as plt
from integral import *
import Labs.methods as methods
dh = 0.5/(12**0.5)#Погрешность линейки
noise_A = 0.340# Наведенный шум в катушках (Амплитуда)
noise_RMS = noise_A*0.5**0.5 #
noise_F  =50#Частота шума
h0 = 0.167

f =open("data.txt","r")
S = []
T1 = []
T_1 = []
dT_1 = []
T2 = []
dT = []
U0 = []
U1 = []
U2 = []
dU = []
dS = 0.005
dS1 = []
S1 = []
S_1 = []
S_2 = []
S_0 = []
U_1 = []
f.readline()
for line in f:
    #print(line)
    s,t1, t2, u0, u1, u2, dt, du  = map(float, line.split())
    S.append(s+h0)
    T1.append(t1)
    T2.append(t2)
    dT.append(dt/25)
    U0.append(u0)
    U1.append(u1)
    U2.append(u2)

    S_0.append(h0)
    S_1.append(s+h0)
    S_2.append(2*s+h0)



    #S1.append(h0)
    dT_1.append(dt/25)
    dT_1.append(dt/25*2**0.5)
    dS1.append(dS)
    dS1.append(dS*2**0.5)
    U_1.append(u0)
    S1.append(s+h0)
    T_1.append(t1)
    T_1.append(t2+t1)
    U_1.append(u1)
    S1.append(2*s+h0)
    U_1.append(u2)
    dU.append(du/25)

def Xi(g):
    Xi_2 = 0
    for i in range(len(T_1)):
        s = S1[i]
        t_pred = (2*(s)/g[0] )**0.5-(2*h0/g[0])**0.5
        Xi_2 += (T_1[i] - t_pred)**2/(dT_1[i]**2 + (dS1[i]/(g*T_1[i]))**2)
    return Xi_2
def f(x):
    return x**3

dot = np.array([10], dtype=np.float64)
mn = get_min(Xi, dot, 0.01)

print(fr"g = {mn[0][0]} +- {mn[1]},   min(Xi^2) =  {Xi(mn[0])[0]},   Степеннй свободы: {len(T_1) - 1}, {methods.stats.chi2.sf(Xi(mn[0])[0], len(T_1) - 1)}")

#mn[0][0] = 9.8
s = h0#min(S1)
g = mn[0][0]
ds = 0.01
predx = []
predy = []
for i in range(len(dT_1)):
    pass
    #dT_1[i] = (dT_1[i]**2 + (dS/(g*T_1[i]))**2)**0.5

while s < max(S1):
    predy.append((2*(s)/mn[0][0] )**0.5-(2*h0/mn[0][0])**0.5)
    predx.append(s)
    s += ds

#plt.figure(figsize=(11.7,8.3))

plt.plot(predx, predy, label = fr'predicted g = {round(mn[0][0], 2)} +- {round(mn[1], 2)}', color = 'blue')
plt.errorbar(S1, T_1, fmt = ".", label = "$T_i$", xerr=dS, yerr=dT_1, color = "red")
#plt.errorbar(S2,T2, fmt = ".", xerr= dS, yerr = dT, label = "T2")
plt.errorbar([0],[0], fmt = ".")
plt.grid(True)
#plt.show()



#plt.errorbar(S_0,U0, fmt = ".", label = "U0")
#plt.errorbar(S_1,U1, fmt = ".", label = "U1")
#plt.errorbar(S_2,U2, fmt = ".", label ="U2")
plt.legend()
plt.xlabel("X, м")
plt.ylabel("T, с")
#plt.savefig("G2.png", dpi = 600)
plt.show()