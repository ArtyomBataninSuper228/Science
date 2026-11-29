import random

P = 10
U = 14
T = 1/100
C = 6600/1000000
E_0 = C*U**2/2
E_1 = E_0 - P*T
U_1 = (2*E_1/C)**0.5
print(U_1)
f = open("data.txt", mode="wb")
b = []
for j in range(100):
    for i in range(100):
        b.append(random.randint(0, 255))
f.write(bytes(b))
f.close()