import matplotlib.pyplot as plt
import numpy as np
t=np.arange(0.0,4,0.001)
s=5*np.exp(-2*t)
plt.plot(t,s)
plt.xlabel('time (s)')
plt.ylabel('Amplitube')
plt.title('Exponential signal') 
plt.grid(True)
plt.savefig("test.png")
plt.show()