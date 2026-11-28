import matplotlib.pyplot as plt
import numpy as np

labels = ['Job', 'Income', 'Creativity','Difficulty', 'Immigration']

electrical = [95, 80, 90, 85, 80]
mechanical = [85, 75, 85, 80, 75]
computer = [90, 90, 95, 85, 95]
civil = [80, 75, 80, 80, 70]
electronics = [95, 80, 85, 75, 85]
chemical = [70, 85, 80, 90, 90]

angles = np.linspace(0, 2*np.pi, len(labels), endpoint=False)
angles = np.append(angles, angles[0])

electrical=electrical+[electrical[0]]
mechanical=mechanical+[mechanical[0]]
computer=computer+[computer[0]]
civil=civil+[civil[0]]
electronics=electronics+[electronics[0]]
chemical=chemical+[chemical[0]]
plt.polar(angles, electrical, 'r-o', label='Electrical')
plt.polar(angles, mechanical, 'b-o', label='Mechanical')
plt.polar(angles, computer, 'g-o', label='Computer')
plt.polar(angles, civil, 'y-o', label='Civil')
plt.polar(angles, electronics, 'm-o', label='electronics')
plt.polar(angles, chemical, 'c-o', label='Chemical')

plt.yticks(range(0, 101, 20))
plt.xticks(angles[:-1], labels)

plt.title('Engineering Fields Comparison')
plt.legend()
plt.show()