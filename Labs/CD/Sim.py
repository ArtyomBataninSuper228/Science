import math

from Light_sym.Simulation import *

L = 1000
S = 500
l = 4
n = 0

W = 2

if __name__ == "__main__":
    num = 0
    def draw_rect(Y,X,h,w):
        for x in range(int(X), int(X+w)):
            for y in range(int(Y), int(Y+h)):
                if x >= 1000 or y >= 2000:
                    continue
                sim.masses[x][y] = 99999
    def f():
        global sim, num, to_show
        num += 1
        if num%5 == 0:
            to_show.copy_(sim.masses)
            mn = (to_show[:, 500:]).min()
            mx = (to_show[:, 500:1700]).max()
            mx*=1
            to_show = ((to_show-mn) * float(255 / (max((10 ** -19, mx - mn)))))
            #print(to_show.min(), to_show.max())
            to_show8 = to_show.to(torch.uint8)
            show = to_show8.cpu().numpy()#((to_show.cpu().numpy() - float(mn)) * float(255 / (max((10 ** -19, mx - mn))))).astype("uint8")
            # show *= int((255/(show.max()-show.min())))
            cv.imshow("field", cv.resize(show, (4000, 2000), cv.INTER_LINEAR))
            cv.waitKey(1)
            #time.sleep(0.1)
        if sim.T*2*c/10 <= 10:
            sim.field[:, 200] = 10*np.sin(sim.T*2*np.pi*c/l)
        sim.field[:,0] = sim.field[:,1]
        sim.field[:,-1] = sim.field[:,-2]
        sim.field[0, :] = sim.field[1,:]
        sim.field[-1, :] = sim.field[-2, :]

    c = 343
    dt = 10 ** -4
    shape = (1000, 2000)

    sim = Simulation(shape, c=c, dt=dt, device=torch.device("cpu"))
    #sim.masses[:, 0:201] = 999
    #sim.field[500][500] = 10
    '''
    for i in range(100):
        for j in range(100):
            if((i-50)**2 + (j-50)**2) <= 50**2:
                sim.field[i+450][j+450] = 10
    '''
    x = L / 2
    while x > 0:
        dx = l * (S ** 2 + x ** 2) ** 0.5 / x

        n += 1
        draw_rect(500, 500+x, W, dx/2)
        draw_rect(500, 500-x-dx/2, W, dx/2)
        x -= dx
    for i in range(400):
        sim.masses[:, 502+i] = 1#+i/4











    sim.f = f
    to_show = torch.zeros(shape, dtype=sim.dtype)
    to_show8 = torch.zeros(shape, dtype=torch.uint8)
    i = 0
    sim.set_max_dt()
    sim.toe = 500000 / 343

    '''
    sim.update()
    x = []
    y = []
    for i in range(500, 1000):
        x.append(float(sim.field[i][500]))
        y.append(i)
    plt.plot(y, x)
    plt.show()


    '''
    #t = Thread(target=sim.update)
    #t.start()
    sim.update()

