from integral import *
import json
d= open("darkerror.txt")
dark = json.load(d)
d.close()
f = open("dt500_n2000.txt")
data = json.load(f)
f.close()
activity = data["mean"] - dark["mean"]/2
accuracy = (data["accuracy:"]**2 + (dark["accuracy:"]/2)**2)**0.5
activity *= 2
accuracy *= 2
accuracy = round(accuracy, 2)
activity = round(activity, 2)
print(activity, "+-", accuracy)