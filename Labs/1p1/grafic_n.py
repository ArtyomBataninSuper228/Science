from matplotlib import pyplot as plt

f = open("dt10_n1000.dat")
M = []
x = 0
n = 1
for line in f:
    M.append(int(line))
m = sum(M) / len(M)

sgma = []
for i in range(len(M)):
    x += M[i]
    sgma.append((x/n))
    n += 1

plt.plot(sgma[0:200])
plt.xlabel("Кол-во измерений")
plt.ylabel("Среднее значение")
plt.savefig("analys_10.png", dpi = 600)