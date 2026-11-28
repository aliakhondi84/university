import matplotlib.pyplot as plt
import numpy as np
labels=['speed','shot','pass','Dribble','Defense']
pedri=[75,70,95,85,70]
yamal=[90,85,85,95,45]
raqhinha=[90,90,70,88,60]
angles=np.linspace(0,2*np.pi,len(labels),endpoint=False)
pedri=pedri+[pedri[0]]
yamal=yamal+[yamal[0]]
raqhinha=raqhinha+[raqhinha[0]]
angles=np.append(angles,angles[0])
plt.polar(angles,pedri,'r-o',label='pedri')
plt.polar(angles,yamal,'b-o',label='yamal')
plt.polar(angles,raqhinha,'g-o',label='raqhinha')
plt.fill(angles,pedri,alpha=0.1)
plt.fill(angles,yamal,alpha=0.1)
plt.fill(angles,raqhinha,alpha=0.1)
plt.xticks(angles[:-1],labels)
plt.yticks(range(0,101,20))
plt.title('Barcelona players comparison')
plt.legend(loc='upper right')
plt.show()