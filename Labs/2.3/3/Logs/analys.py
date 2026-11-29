from matplotlib import pyplot as plt

f = open("stab.txt")
f.readline()
f.readline()
I = []
U = []
for line in f.readlines():
    u, i = map(float, line.replace(',', '.').split('\t'))
    I.append(i)
    U.append(u)
plt.errorbar(U, I, fmt = ".")
plt.xlabel('U, В')
plt.ylabel('I, мА')
plt.show()