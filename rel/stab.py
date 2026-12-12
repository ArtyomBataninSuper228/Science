U_o  = 10
k = 1.25
while 1:
    a = input()
    if a[0] == "u":
        r1, r2 = map(float, a[1:].split())
        print(k*(r2/r1 + 1))
    else:
        r1 = int(input())
        r2 = (U_o/k-1)*r1
        print(r2)