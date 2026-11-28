import matplotlib.pyplot as plt
values=[71,29]
labels=['Water','Land']
colors=['blue','green']
explode=[0.5,0]
plt.pie(values,labels=labels,colors=colors,explode=explode,autopct='%1.0f%%')

plt.title('Earth water and Land')
plt.show()