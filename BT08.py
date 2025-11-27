import numpy as np
import matplotlib.pyplot as plt

#Lấy ra các tháng từ 1 đến 12 
months = np.arange(1, 13)
# Lượng mưa trong năm
rainfall = [10, 15, 30, 120, 200, 250, 280, 220, 150, 80, 30, 15]
# Nhiệt độ trong năm
temperature = [20, 22, 25, 28, 30, 32, 31, 30, 28, 26, 23, 21]

fig, ax = plt.subplots(figsize=(12, 6))

ax.plot(months, temperature, marker='o', linestyle='--', color='r', label='Nhiệt độ (°C)')
ax.bar(months, rainfall, color='b', alpha=0.5, label='Lượng mưa (mm)')
ax.set_title("Biểu đồ Nhiệt độ và Lượng mưa trong năm 2025")

plt.savefig("NhietDo_LuongMua_2025.png", bbox_inches='tight')
plt.grid(True)
plt.show()