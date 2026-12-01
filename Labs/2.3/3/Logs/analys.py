from matplotlib import pyplot as plt
import os

def analys(fname):
    f = open(fname)
    f.readline()
    f.readline()
    I = []
    U = []
    for line in f.readlines():
        u, i = map(float, line.replace(',', '.').split('\t'))
        I.append(i)
        U.append(u)
    plt.errorbar(U[::10], I[::10], fmt=".", yerr=50/4096)
    plt.xlabel('U, В')
    plt.ylabel('I, мА')

    plt.savefig("".join(fname.split(".")[:-1]) + "percent.png", dpi = 600)
    plt.close()

for i in sorted(os.listdir(".")):
    try:
        analys(i)
    except ValueError as e:
        pass