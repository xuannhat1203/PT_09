import matplotlib.pyplot as plt
import numpy as np

x = np.array([0, 0.5, 1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 5.5, 6, 6.5, 7, 7.5, 8, 8.5, 9, 9.5, 10])
y = 2*x + 3

fig, ax = plt.subplots()
ax.plot(x, y, marker='o', linestyle='--', color='r')
ax.set_title("Đồ thị hàm bậc nhất y = 2x + 3")
ax.set_xlabel("Giá trị x")
ax.set_ylabel("Giá trị y")
plt.grid(True, linestyle='--', alpha=0.6)

plt.show()
