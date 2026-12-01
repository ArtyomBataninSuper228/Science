import os

from integral import *
def analys(filename):
    f = open(filename, 'r')
    data = dict()
    for i in range(4):
        print()
    print(filename)
    for i in range(4):
        key, val = f.readline().split(":")
        data[key] = val[:-1]
    m = []
    m2 = [None]
    for i in range(5):
        m.append(float(f.readline()))
    lines = f.readlines()
    if len(lines) > 5:
        m2 = []
        for i in range(1, len(lines)):
            m2.append(float(lines[i]))
    try:
        fs = int(data["fs "])
        data["is fs"] = True
    except e:
        data["is fs"] = (False, e)
        pass
    for i in data.keys():
        print(i, ": ", data[i])
    #print(fr"median: {median(m)}, sigma: {dispersion(m)**0.5}, +- {(dispersion(m)/(len(m)-1))**0.5}")
    print(fr" {median(m)} & {dispersion(m) ** 0.5} & {(dispersion(m) / (len(m) - 1)) ** 0.5}")
    if(len(lines) > 5):
        print(fr" {median(m2)} & {dispersion(m2) ** 0.5} & {(dispersion(m2) / (len(m2) - 1)) ** 0.5}")
    #    print(fr"median: {median(m2)}, sigma: {dispersion(m2)**0.5}, +- {(dispersion(m2) / (len(m2) - 1)) ** 0.5}")


def do():
    for i in sorted(os.listdir(".")):
        try:
            analys(i)
        except:
            pass
if __name__ == "__main__":
    do()