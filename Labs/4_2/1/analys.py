di = 3.7*10**(-7)
f = open("data")
f.readline()
Nominal = [300, 120000, 1500, 5600, 0.01, 1]
R = [313.34, 122000, 1500.2, 5683.9, 0.0001*98.19, 0.001*998.64]
Tester = [313.6, 121.9, 1600, 5680]
errorclass = 0.1

for i in R[-2:]:
    print(i/100*errorclass * 1000)