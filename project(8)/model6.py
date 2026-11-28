import matplotlib.pyplot as plt
classes=['First','second','third','fourth','fifth','sixth']
grades=[19,18,20,16,17,17.5]
plt.yticks(range(1,21,1))
plt.bar(classes,grades)
plt.xlabel('classes',)
plt.ylabel('grades')
plt.title('students grades')
plt.legend(['Average Grades'])
plt.grid()
plt.show()