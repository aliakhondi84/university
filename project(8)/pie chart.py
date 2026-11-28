import matplotlib.pyplot as plt
values=[20,5,15]
labels=['Accepted','withdrawal','Not Accepted']
colors=['green','white','red']
plt.pie(values,labels=labels,colors=colors,autopct='%1.1f%%',startangle=90)
plt.title('Electical engineering Acceptance')
plt.show()