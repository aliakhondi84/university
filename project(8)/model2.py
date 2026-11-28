import matplotlib.pyplot as plt
import numpy as np
t=np.arange(0,2,0.001)
s=4*np.sin(4*np.pi*t)
plt.plot(t,s)
plt.xlabel('time (s)')
plt.ylabel('Amplitube')
plt.title('Time signal') 
plt.grid(True)
plt.savefig("test.png")
plt.show()