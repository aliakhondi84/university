import matplotlib.pyplot as plt
years=['1402','1403','1404','1405']
Accepted=[20,18,14,10]
plt.yticks(range(0,40,2))
plt.bar(years,Accepted,color='green')
plt.xlabel('Year')
plt.ylabel('Number of Accepted Students')
plt.title('Electical engineering Acceptance')
plt.grid(axis='y')
plt.show()
