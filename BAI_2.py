saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]



while True:
    choice = input("""
===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====
1. Xem danh sách sổ tiết kiệm
2. Mở sổ tiết kiệm mới
3. Cập nhật thông tin sổ tiết kiệm
4. Tất toán hoặc xóa sổ tiết kiệm
5. Tính lãi dự kiến khi đến hạn
6. Kiểm tra điều kiện rút trước hạn
7. Thoát chương trình

Nhập lựa chọn của bạn : 1 - 7 : 
""")
    
    match choice:
        case "1":
            if len(saving_accounts) == 0:
                print("Danh sách hiện đang trống")
            else:
                print("------------------------------------------")
                for index , user in enumerate(saving_accounts , start=1):
                    print(f"Mã số : {user['account_id']} | Khách hàng : {user['customer_name']} | Số tiền gửi : {user['balance']} | Kỳ hạn {user['term_months']} tháng | Lãi suất {user['interest_rate']}%Năm | Trạng thái : {user['status']} ")

        case "2":
            new_note_id = input("Nhập mã sổ tiết kiệm mới : ").strip().upper()
            isfound = False
            for user_noteid in saving_accounts:
                if user_noteid['account_id'] == new_note_id:
                    isfound = True
                    break
            if isfound == True:
                print(f"{new_note_id} đã tồn tại trong danh sách!")
                continue
            if new_note_id == "":
                print("Mã không được để trống")
                continue
            new_name_input = input("Nhập tên người dùng mới : ").strip().lower().title()
            if new_name_input == "":
                print("Tên không được để trống")
                continue
            try:
                new_balance_input = int(input("Nhập số tiền gửi tiêt kiệm : "))    
            except ValueError:
                print("Sai định dạng")        
                continue
            if new_balance_input < 0 :
                print("Số tiền gửi phải là số nguyên dương")
                continue

            try:
                new_month_input = int(input("Nhập số tháng gửi tiết kiệm :  "))
            except ValueError:
                print("Sai định dạng")
                continue
            if new_month_input < 0:
                print("Sô năm tháng phải là số nguyên dương")
                continue
            
            try:
                new_interest_input = float(input("Nhập lãi suất tháng :  "))
            except ValueError:
                print("Sai định dạng")
                continue
            if new_interest_input < 0:
                print("Lãi suất năm phải là số thực lơn hơn 0")
                continue
            new_user_saving = {
                "account_id": new_note_id,
                "customer_name": new_name_input,
                "balance": new_balance_input,
                "term_months": new_month_input,
                "interest_rate": new_interest_input,
                "status": "active"
            }
            saving_accounts.append(new_user_saving)

        case "3":
            update_note_id = input("Nhập mã sổ tiết kiệm cần cập nhật : ").strip().upper()
            isfound = False
            if update_note_id == "":
                print("Mã không được để trống")
                continue
            for user_noteid in saving_accounts:
                if user_noteid['account_id'] == update_note_id and user_noteid['status'] == 'active' :
                    isfound = True
                    print(f"Đang cập nhật {update_note_id}")
                    update_name_input = input("Nhập tên người dùng mới : ").strip().lower().title()
                    if update_name_input == "":
                        print("Tên không được để trống")
                        continue
                    try:
                        update_balance_input = int(input("Nhập số tiền gửi tiêt kiệm : "))    
                    except ValueError:
                        print("Sai định dạng")        
                        continue
                    if update_balance_input < 0 :
                        print("Số tiền gửi phải là số nguyên dương")
                        continue

                    try:
                        update_month_input = int(input("Nhập số tháng gửi tiết kiệm :  "))
                    except ValueError:
                        print("Sai định dạng")
                        continue
                    if update_month_input < 0:
                        print("Sô năm tháng phải là số nguyên dương")
                        continue
                    
                    try:
                        update_interest_input = float(input("Nhập lãi suất tháng :  "))
                    except ValueError:
                        print("Sai định dạng")
                        continue
                    if update_interest_input < 0:
                        print("Lãi suất năm phải là số thực lơn hơn 0")
                        continue
                    user_noteid.update({
                        "customer_name": update_name_input,
                        "balance": update_balance_input,
                        "term_months": update_month_input,
                        "interest_rate": update_interest_input,
                        "status": "active"
                    })
                elif user_noteid['account_id'] == update_note_id   and user_noteid['status'] == 'closed':
                    isfound = True
                    print("Không thể cập nhật sổ bị tất toán")
                    break
            if isfound == False:
                print(f"{update_note_id} Không tồn tại trong danh sách!")
                continue

        case "4":
                suspend_note_id = input("Nhập mã sổ tiết kiệm cần tất toán : ").strip().upper()
                isfound = False
                if suspend_note_id == "":
                    print("Mã không được để trống")
                    continue
                for user_noteid in saving_accounts:
                    if user_noteid['account_id'] == suspend_note_id and user_noteid['status'] == 'active' :
                       isfound = True
                       user_noteid['status'] = 'closed'
                       print(f"Đã tất toàn sổ có id {suspend_note_id}")
                       break

                if isfound == False:
                    print(f"{suspend_note_id} Không tồn tại trong danh sách!")
                    continue
        case "5":
            inter_pay_id = input("Nhập mã sổ tiết kiệm cần tính lãi dự kiến : ").strip().upper()
            isfound = False
            if inter_pay_id == "":
                    print("Mã không được để trống")
                    continue
            for user_noteid in saving_accounts:
               if user_noteid['account_id'] == inter_pay_id and user_noteid['status'] == 'active' :
                       isfound = True
                       interest_money = user_noteid['balance'] * (user_noteid['interest_rate'] / 100) * (user_noteid['term_months'] / 12)
                       amount_get = user_noteid['balance'] * interest_money
                       print(f"Số tiền lãi dự kiến là {interest_money:.2f} VND | Tổng số tiền nhân được : {amount_get:.2f} VND")
                       break     
               elif user_noteid['account_id'] == inter_pay_id and user_noteid['status'] == 'closed' :
                   isfound = True
                   print("Không thể tính lãi cho sổ bị tất toán")
                   break

            if isfound == False:
                print(f"{inter_pay_id} Không tồn tại trong danh sách!")
                continue          
        
        case "6":
            early_withdraw_id = input("Nhập mã sổ tiết kiệm cần tính lãi rút trước: ").strip().upper()
            isfound = False
            if early_withdraw_id == "":
                    print("Mã không được để trống")
                    continue
            try:
                set_month = int(input("Nhập số tiền lãi thực gửi : "))
            except ValueError:
                print("Nhập sai định dạng")
                continue
            if set_month <= 0:
                print("Số tiền lãi thực gửi phải lơn hơn 0")
                continue


            for user_noteid in saving_accounts:
               if user_noteid['account_id'] == early_withdraw_id and user_noteid['status'] == 'active' :
                       isfound = True
                       if user_noteid['term_months'] > set_month:
                           interest_set = 0.5
                       else:
                           interest_set = user_noteid['interest_rate']
                       interest_cal = user_noteid['balance'] * (interest_set / 100) * user_noteid['term_months'] / 12
                       amount_cal = user_noteid['balance'] * interest_cal
                       print(f"Số tiền lãi dự kiến là {interest_cal:.2f} VND | Tổng số tiền nhân được : {amount_cal:.2f} VND")
                       break     
               elif user_noteid['account_id'] == early_withdraw_id and user_noteid['status'] == 'closed' :
                   isfound = True
                   print("Không thể tính lãi cho sổ bị tất toán")
                   break

            if isfound == False:
                print(f"{early_withdraw_id} Không tồn tại trong danh sách!")
                continue          
        case "7":
            print("Thoát chương trình")
            break
        case _ :
            print("Vui lòng nhập 1 - 7")