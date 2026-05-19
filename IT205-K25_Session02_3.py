fullname = input("Nhập họ và tên bệnh nhân: ")
age = int(input("Nhập tuổi bệnh nhân: "))

if age < 6:
    triage_result = "ƯU TIÊN: Bệnh nhi"
elif age >= 80:
    triage_result = "ƯU TIÊN: Người cao tuổi"
else:
    triage_result = "KHÁM THƯỜNG"


print("PHIẾU KHÁM BỆNH ĐIỆN TỬ")
print(f" Họ và tên : {fullname}")
print(f" Tuổi      : {age} tuổi")
print(f" Phân luồng: {triage_result}")