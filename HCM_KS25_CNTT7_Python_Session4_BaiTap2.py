sum = 0
flag = 0
number_day = 7 
for i in range (number_day):
    revenue = int(input(f"Nhập doanh thu ngày {i+1} "))
    sum = sum + revenue
    if (revenue >= 5000000):
        flag = flag + 1

print(f"--- BÁO CÁO DOANH THU TUẦN RIKKEI STORE ---")
print(f"Tổng doanh thu cả tuần {sum} VND")
print(f"Doanh thu trung bình mỗi ngày {sum/number_day} VND")
print(f"Số ngày đạt doanh thu mục tiêu (>= 5,000,000 VND): {flag} ngày")