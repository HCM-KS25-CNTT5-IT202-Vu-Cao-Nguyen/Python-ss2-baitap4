patient_age = int(input("Nhập tuổi bệnh nhân: "))
systolic_blood = int(input("Nhập nhịp huyết áp tâm thu: "))
boold_sugar = int(input("Nhập đường huyết bệnh nhân: "))

if patient_age < 75:
    if 90 < systolic_blood < 140:
        if boold_sugar < 150:
            print("Đủ điều kiện phẫu thuật")
else:
    print("Không đủ điều kiện phẫu thuật")

