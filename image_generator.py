
import cv2
import numpy as np

def generate_terminal_file(file , output = "out.txt", width = 50, kant = False, k = 0.3):
    image = cv2.imread(file).astype(np.uint16)
    sr = image.sum()/image.shape[0]/image.shape[1]
    print(sr)

    height = round(image.shape[1]/image.shape[0]*width*k)
    image = cv2.resize(image, (width, height), interpolation=cv2.INTER_AREA)
    res = ""
    #print(width, height, image.shape)
    for i in range(image.shape[0]):
        for j in range(image.shape[1]):
            if kant and (i == 0 or i == image.shape[0]-1):
                res += "_"
                continue
            if kant and (j == 0 or j == image.shape[1]-1):
                res += "|"
                continue
            s = sum(image[i][j]) - sr
            if s> 100:
                res+= "#"
            elif s> 10:
                res+= "+"
            elif s > 1:
                res+= "."
            else:
                res+= " "
        res+="\n"

    f = open(output, "w")
    f.write(res)
    f.close()
if __name__ == "__main__":
    generate_terminal_file("Labs/ORG/project/Mir_insignia.png", kant = True,width = 50)
    #generate_terminal_file("buran.gif", kant=True, width=100, k = 0.2)

