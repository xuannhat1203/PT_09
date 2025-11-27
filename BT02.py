import numpy as np
import matplotlib.pyplot as plt
x = 2

y = x**3

plt.figure(figsize=(6, 6))
plt.plot(x, y, color='red', linewidth=3)

plt.title("Đồ thị hàm bậc ba y = x³")
plt.xlabel("Giá trị x")
plt.ylabel("Giá trị y")

plt.grid(True, linestyle='--', alpha=0.6)

plt.show()
