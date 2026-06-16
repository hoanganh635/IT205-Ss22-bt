import logging
devices = [

    {'id': 'M01', 'location': 'Mechanical Shop A', 'old_index': 1200, 'new_index': 4500, 'status': 'Normal'},

    {'id': 'M02', 'location': 'Assembly Line B', 'old_index': 2300, 'new_index': 8500, 'status': 'Overload'}

]

logging.basicConfig(
    filename="notice.log",
    filemode="a",
    level=logging.DEBUG,
    format="[%(asctime)s] - [%(levelname)s] : %(message)s", 
    encoding= "utf-8"   
)

choice = 0
while choice != 5:
    print("""
         ======================================================
                 SMART ENERGY MONITOR - PHÒNG CƠ ĐIỆN
         ======================================================
         1. Xem danh sách thiết bị giám sát
         2. Cập nhật chỉ số điện tiêu thụ (check-in)
         3. kích hoạt trạng thái cảnh báo quá tải
         4. Tính tổng lượng điện & chi phí năng lượng
         5. Thoát chương trình
         ======================================================
          """)

    def check_data_not_input(content: str):
        while True:
            data = input(f"{content} : ").strip()
            if(len(data) == 0):
                logging.warning("ko dc bo trống !")
                continue
            return data
            
    
    def check_select_menu(start: int,end: int):
        while True:
            try:
                choice = int(check_data_not_input("Nhập lựa chọn"))
                if(choice < start or choice > end):
                    logging.warning(f"Phải nhập trong khoảng ({start}-->{end}) !")
                    continue
                return choice
            except ValueError:
                logging.error(f"Phải nhập số, trong khoảng ({start}-->{end}) !")
                
    def check_input_id_if_duplicate(input_id,device_list):
        for item in device_list:
            if(input_id == item["id"]):
                raise ValueError(f"{input_id} đã tồn tại !")
        return None

    def find_device_index(input_id, device_list):
        for index, item in enumerate(device_list):
            if input_id == item["id"]:
                return index
        raise ValueError(f"Không tìm thấy thiết bị có ID {input_id}")

        
    def check_new_index_elec(old_index):
        while True:
            try:
                check_elec = int(check_data_not_input("Nhập chỉ số mới"))
                if(check_elec < 0):
                    logging.warning("Nhập số nguyên lớn hơn 0")
                    continue
                if(check_elec < old_index):
                    logging.warning("Chỉ số mới ko dc nhỏ hơn chỉ số cũ")
                    continue
                return check_elec
            except ValueError:
                logging.warning("Phải nhập số")
    
                    
                                
    def show_all_items(device_list):
        if(len(device_list)):
            print("===================DANH SÁCH THIẾT BỊ===================")
            print(f"| {"STT":<10} |"
                  f" {"Mã TB":<10} |"
                  f" {"Vị Trí Phân Xưởng":<30} |"
                  f" {"Chỉ Số Cũ":>15} |"
                  f" {"Chỉ Số Mới":>15} |"
                  f" {"Trạng Thái":<15} |")
            print("---------------------------------------------------------")
            for i,item in enumerate (device_list,1):
                print(f"| {i:<10} |"
                  f" {item["id"]:<10} |"
                  f" {item["location"]:<30} |"
                  f" {item["old_index"]:>15} |"
                  f" {item["new_index"]:>15} |"
                  f" {item["status"]:<15} |")
            print("---------------------------------------------------------")    
        else:
            logging.info("Hiện hệ thống chưa có thiết bị nào ")
            

    choice = check_select_menu(1,5)
    
    match choice:
        case 1:
            print("1. Xem danh sách thiết bị giám sát")
            show_all_items(devices)
            
        case 2:
            print("2. Cập nhật chỉ số điện tiêu thụ (check-in)")
            input_id = check_data_not_input("Nhập ID")
            try:
                find_id = find_device_index(input_id,devices)
            except ValueError as e:
                logging.warning(e)
                break
            
            old_index = devices[find_id]["old_index"]  
            input_new_index_elec = check_new_index_elec(old_index)
            devices[find_id]["new_index"] = input_new_index_elec
            logging.info(f"thiet bi {input_id} da dc cap nhat so lieu moi")
        
        case 3:
            print("3. kích hoạt trạng thái cảnh báo quá tải")
            input_id = check_data_not_input("Nhập ID")
            try:
                find_index = find_device_index(input_id,devices)    
            except ValueError as e:
                logging.warning(e)
                continue
            
            elec_used = devices[find_index]["new_index"] - devices[find_index]["old_index"]
            if(elec_used > 5000):
                if(devices[find_index]["status"] == "Normal"):
                    devices[find_index]["status"] = "Overload"
                    logging.warning(f"Thiet bi {input_id} da dc kich hoat trang thai overload")
                else:
                    logging.warning("Thao tac bi huy, da dc kich hoat overload tu truoc")
            else:
                logging.info("dien nang tieu thu chua vuot nguong")        
                
        case 5:
            print("Thoát")