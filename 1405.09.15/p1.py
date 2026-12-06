import random
import math
import matplotlib.pyplot as plt
x = []
y = []
for i in range(20):
    angle = 2 * math.pi * i / 20
    r = random.randint(3,8)
    x.append(10 + r * math.cos(angle))
    y.append(10 + r * math.sin(angle))

x.append(x[0])
y.append(y[0])

plt.plot(x, y, '-o')
plt.plot(x, y,'r.')
plt.grid()
plt.show()