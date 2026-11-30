from math import *
import numpy as np
import copy

g = 9.8
rho = 1.225
m = 5/1000
S = np.pi*(0.25/100)**2

classic_sys = np.matrix([0, 0, m, S], dtype=np.float64)#x, v, k, m
def create_G_sys(x, v, m, S):
    return np.matrix([x, v, m, S], dtype= np.float64)
def get_diff(sys):
    return -g + rho*sys[0, 3]*sys[0, 1]**2/2/sys[0, 2]

def do_step(sys, h, k):
    sys = copy.copy(sys)
    sys[0, 1] += k*h
    sys[0, 0] += sys[0, 1]*h
    return sys
