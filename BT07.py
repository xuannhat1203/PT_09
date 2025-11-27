import matplotlib.pyplot as plt

san_pham = ["Áo", "Quần", "Giày", "Túi", "Mũ", "Tất"]
doanh_so = [150, 120, 200, 90, 65, 80]

plt.figure(figsize=(8, 5))
bars = plt.bar(san_pham, doanh_so, color='green', edgecolor='black')

for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width()/2,
        height,
        str(height),
        ha='center',
        va='bottom',
        color='white',
        fontweight='bold'
    )
plt.title("Doanh số bán hàng tháng 10/2025")

plt.xlabel("Sản phẩm")
plt.ylabel("Doanh số (triệu)")

plt.grid(axis='y', linestyle='--', alpha=0.4)

plt.show()
