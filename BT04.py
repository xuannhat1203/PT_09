import numpy as np
import matplotlib.pyplot as plt
fig , ax = plt.subplots()
x = np.linspace(0, 2*np.pi, 200)

y1 = np.sin(x)
y2 = np.cos(x)

plt.plot(x, y1, label='sin(x)', color='b')
plt.plot(x, y2, label='cos(x)', color='r')

plt.show()