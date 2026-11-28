import matplotlib.pyplot as plt
import numpy as np
labels=['protection','Heat','Friction','Cleaning','Stability']
oil=[90,85,80,95,85]
angles=np.linspace(0,2*np.pi,len(labels),endpoint=False)
oil=oil+[oil[0]]
angles=np.append(angles,angles[0])
plt.polar(angles,oil,'y-o',label='Engine oil')
plt.fill(angles,oil,alpha=0.2)
plt.xticks(angles[:-1],labels)
plt.yticks(range(0,101,20))
plt.title('Engine oil performance')
plt.legend()
plt.show()