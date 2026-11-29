from integral import *

f = open("diametr", "r")

L = []
D = []

for i in f.readlines():
    l, d = list(map(float, i.split()))
    D.append(d)
    L.append(l)
    print(fr"{int(l * 100)} & {round(d*1000, 2)} \\ \hline")
disp = dispersion(D)/(len(D)**0.5)
D_i = median(D)
print(f"{D_i*1000} +- {disp**0.5*1000}")