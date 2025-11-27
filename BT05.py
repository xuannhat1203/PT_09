import numpy as np
import matplotlib.pyplot as plt
fig, ax = plt.subplots()
x = np.linspace(0,10,10)

y1 = 2*x + 1
y2 = -x + 10

plt.set_title("Giao điểm của hai đường thẳng")
ax.plot(x, y1, label='y = 2x + 1', color='b')
ax.plot(x, y2, label='y = -x + 10', color='r')
ax.legend()


plt.show()

