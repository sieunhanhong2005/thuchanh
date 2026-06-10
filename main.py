staff_list = []

while True:
    print("----QUAN LY NHAN SU - STAFF MANAGER MENU-----")
    print("1. Them nhan vien moi")
    print("2. Hien thi danh sach nhan vien")
    print("3. Xoa nhan vien theo ID")
    print("4. Thoat chuong trinh")
    
    user_choice = input("Moi ban nhap lua chon cua minh: ").strip()
    
    if user_choice not in ["1","2","3","4"]:
        print("Lua chon ko hop le. Vui long nhap lai")
        continue
        
    if user_choice == "1":
        print("Moi ban them nhan vien moi: ")
        
        if len(staff_list) == 0:
            next_id = 101
        else:
            next_id = staff_list[-1]["id"] + 1
            
        while True:
            employee_name = input("Nhap ten nhan vien: ")
            if len(employee_name.strip()) > 0:
                break
            print("Ten khong duoc de trong. Vui long nhap lai")
            
        while True:
            try:
                employee_salary = float(input("Nhap muc luong: "))
                if employee_salary > 0:
                    break
                print("Muc luong phai lon hon 0. Vui long nhap lai")
            except ValueError:
                print("Muc luong phai la 1 so thuc hop le. Vui long nhap lai")
                
        new_employee = {
            "id": next_id,
            "name": employee_name,
            "salary": employee_salary
        }
        staff_list.append(new_employee)
        print(f"Them nhan vien thanh cong. ID: {next_id}")
        
    elif user_choice == "2":
        if len(staff_list) == 0:
            print("Chua co du lieu nhan su")
            continue
        print(f"{'stt':<5}   |   {'Ma nhan vien':<10}   |   {'Ten nhan vien':<30}   |   {'Muc luong':>16}")
        
        stt = 1
        for employee in staff_list:
            print(f"{stt:<5}   |   {employee['id']:<10}   |   {employee['name']:<30}   |   {employee['salary']:>16}")
            stt += 1
            
    elif user_choice == "3":
        if len(staff_list) == 0:
            print("Chua co du lieu nhan su de xoa")
            continue
        try:
            target_id = int(input("Nhap ID ban muon xoa: "))
        except ValueError:
            print("ID nhan vien phai la 1 so hop le")
            continue
        
        found_index = -1
        for i in range(len(staff_list)):
            if staff_list[i]["id"] == target_id:
                found_index = i
                break
        
        if found_index == -1:
            print("Ko tim thay nhan vien de xoa")
        else:
            remove_employee = staff_list.pop(found_index)
            print(f"Da xoa nhan vien co ID: {target_id} thanh cong")
            
    elif user_choice == "4":
        print("Thoat chuong trinh")
        break