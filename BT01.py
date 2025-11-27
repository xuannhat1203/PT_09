import matplotlib.pyplot as plt
numbers = [1, 2, 3, 4, 5]
values = [10, 15, 7, 12, 9]

fig, ax = plt.subplots()
ax.plot(numbers, values, marker='o', linestyle='--', color='r')
ax.set_title("Biểu đồ tháng 11 năm 2025")
ax.set_xlabel("Ngày trong tháng")
ax.set_ylabel("Giá trị")

plt.show()  