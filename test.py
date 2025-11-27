import matplotlib.pyplot as plt

months = [1,2,3,5,6,7,8,9,10]
sales = [250, 300, 280, 320, 400, 380, 420, 450, 480]
 #khai báo figures: như trang vẽ  và axes : phần được vẽ
 
fig, ax = plt.subplots()


#khai báo dạng lưới
plt.grid(True)

# vẽ biểu đồ cột
ax.plot(months, sales, marker='o', linestyle='--', color='r')
# đặt nhãn , tiêu đề cho biểu đồ
ax.set_title("Biểu đồ tháng 11 năm 2025")
ax.set_xlabel("Ngày trong tháng")
ax.set_ylabel("Giá trị")

#xuất sơ đồ
fig.savefig("Doanh thu tháng 2", bbox_inches='tight')

plt.show()  