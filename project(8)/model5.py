import matplotlib.pyplot as plt
priority=['Low','Medium','high']
values=[20,50,90]
plt.bar(priority,values)
plt.xlabel('Alarm priority')
plt.ylabel('percentage(%)')
plt.title('ISA-18.2 Alarm')
plt.grid()
plt.show()