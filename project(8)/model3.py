import matplotlib.pyplot as plt
import numpy as np
t=np.arange(0.0,3.0,0.001)
s=3+4*np.cos(6*np.pi*t)
plt.plot(t,s)
plt.xlabel('time (s)')
plt.ylabel('Amplitude')
plt.title('Time signal') 
plt.grid(True)
plt.savefig("test.png")
plt.show()