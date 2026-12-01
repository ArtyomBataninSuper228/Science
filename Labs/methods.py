from numpy import *
import copy
from scipy import stats
from matplotlib import pyplot as plt
from math import *

def mround(x, k):
    #print(type(float(x)))
    return round(float(x), int(k))

def split_to_columns(M, n = 20, step = None):
    M = copy.copy(M)
    M.sort()# сортировка массива в порядок элементов по возрастанию
    colums = []
    for i in range(n):# заполняем массив нулями
        colums.append(0)
    mn = min(M)
    mx = max(M)
    if step is None:
        step = (mx - mn)/n # определение ширины колонки
    i = 0
    num_colum = 0
    while i < len(M) and num_colum < n:
        if mn + step*num_colum <= M[i] and M[i] <= mn + step*(num_colum+1): # проверка входит ли элемент в промежуток
            colums[num_colum] += 1
            i += 1
        else:
            num_colum += 1 # переход к следующей колонке

    return colums
def normal_disp(x, m, sigma):
    return 1/((2*pi)**0.5 * sigma) * exp(-1/2*(((x-m))/sigma)**2)

def get_xi_square(columns,  f):
    res = 0
    for i in range(0, len(columns)):
        E = f(i)
        res += ((columns[i] - E)**2)/E
    return res

def poison(n, l):
    return l**n/factorial(n)*e**(-l)
def poison_2(n, l):
    return l**n/gamma(n+1)*e**(-l)


if __name__ == '__main__':

    a = array([1,2,3,4,5, 4, 3, 2, 1], dtype = float64)
    sigma = a.std()
    mn = min(a)
    mx = max(a)
    m = mean(a)
    m3 = stats.moment(a, 3)
    print(a)


    c = []
    for i in range(len(a)):
        c.append(normal_disp(mn + (mx - mn) * i / len(a), m, sigma))
    a /= len(a)
    xi = get_xi_square(a, lambda x: normal_disp(mn + (mx - mn) * x / len(a), m, sigma))
    xi2 = get_xi_square(c, lambda x: normal_disp(mn + (mx - mn) * x / len(a), m, sigma))

    print("mean:", m, "𝜎:", sigma, "central_moment_3:", m3, xi, xi2)
    plt.plot(c)
    plt.plot(a)
    #plt.show()
    n = 27000000  # Частота ПЛИС (27 МГц)
    f = 40000  # Частота звука (40 кГц)
    N = 40  # Число импульсов
    num_emitters = 8

    t_start = 0
    t_stop = int(n * (N / f))  # 27000 тактов

    # Упаковка 1 канала: [32 бита t_stop][32 бита t_start]
    channel_val = (t_stop << 32) | t_start

    # Сборка 512-битного вектора для 8 каналов
    times = 0
    for i in range(num_emitters):
        times |= channel_val << (i * 64)

    print("Dec:", times)
    print("bin", bin(times))
    print("Hex for Verilog:", f"512'h{times:0128x}")

import os

from integral import *
def analys(filename):
    f = open(filename, 'r')
    data = dict()
    for i in range(4):
        continue
        print()
    #print(filename)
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
        data["fs"] = int(data["fs"])
        data["is fs"] = True
    except Exception as e:
        data["is fs"] = False
        pass
    for i in data.keys():
        continue
        print(i, ": ", data[i])
    error = "Не определено"
    if data["is fs"]:
        if data["fs"] == 0:
            error = "Не определено"
        else:
            error = f"{median(m)/data["fs"]/4096*100}"
    #print(fr"median: {median(m)}, sigma: {dispersion(m)**0.5}, +- {(dispersion(m)/(len(m)-1))**0.5}")
    k = 6 - round(math.log(median(m), 10))
    try:
        error = mround(error, k)
    except Exception as e:
        pass
    print(fr" {data["label"]} & {mround(median(m), k)} & {mround(dispersion(m) ** 0.5, k)} & {mround((dispersion(m) / (len(m) - 1)) ** 0.5, k)} & {error} \\ \hline")
    if(len(lines) > 5):
        print(
            fr" {data["label"]} & {mround(median(m2), k)} & {mround(dispersion(m2) ** 0.5, k)} & {mround((dispersion(m2) / (len(m2) - 1)) ** 0.5, k)} & {error} \\ \hline")
    #    print(fr"median: {median(m2)}, sigma: {dispersion(m2)**0.5}, +- {(dispersion(m2) / (len(m2) - 1)) ** 0.5}")


def do():
    for i in sorted(os.listdir(".")):
        try:
            analys(i)
        except ValueError as e:
            pass
if __name__ == "__main__":
    do()

