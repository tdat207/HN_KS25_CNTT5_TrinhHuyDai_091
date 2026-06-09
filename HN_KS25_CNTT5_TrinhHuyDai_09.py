khach_hang = [
    {
        "ma": "TK001",
        "khieu nai": "Khong dang nhap duoc App",
        "ten khach": "Nguyen Van A",
        "cam ket": "30",
        "thuc te": "45",
        "chenh lech": "15",
        "trang thai": "Cảnh báo"
    }
]
# hàm hỗ trợ
def tg_chenh_lech(xu_ly_thuc_te,xu_ly_cam_ket):
    return xu_ly_thuc_te - xu_ly_cam_ket

def phan_loai(vi_pham):
    if vi_pham > 0:
        return "Hoàn hảo"
    elif vi_pham == 0:
        return "Đạt chuẩn"
    elif vi_pham <= 20:
        return "Cảnh báo"
    else:
        return "Nghiêm trọng"

# case 1
def hien_thi(danh_sach):
    if len(danh_sach) == 0:
        print("Chưa có dữ liệu!!!")
        return
    else:
        print(f"{'Mã định danh':< 15} | {'Nội dung sự cố / Khiếu nại':< 15} | {'Tên khách hàng yêu cầu':< 15} | {'Thời gian xử lý cam kết':< 15} | {'Thời gian xử lý thực tế':< 15} | {'Chỉ số thời gian chênh lệch':< 15} | {'Trạng thái vi phạm SLA':< 15}")
        for value in danh_sach:
            print(f"{value['ma']:<15} | {value['khieu nai']:<15} | {value['ten khach']:<15} | {value['cam ket']:<15} | {value['thuc te']:<15} | {value['chenh lech']:<15} | {value['trang thai']:<15}")
    
def them(danh_sach):
    while True:
        if len(danh_sach) == 0:
            print("Chưa có dữ liệu!!!")
            return
        else:        
            ma = input("Mời nhập mã: ")
            if ma != "":
                print("Không được để trống!!!")
                return
            else:
                print("Thêm mã định danh thành công!")
            khieu_nai = input("Mời nhập khieu nai: ")
            if khieu_nai != "":
                print("Không được để trống!!!")
                return
            else:
                print("Thêm khiếu nại thành công!")
            ten = input("Mời nhập tên khách hàng: ")
            if ten != "":
                print("Không được để trống!!!")
                return
            else:
                print("Thêm tên khách hàng thành công!")
            cam_ket = input("Mời nhập thời gian xử lý cam kết: ")
            if cam_ket != "":
                print("Không được để trống!!!")
                return
            else:
                print("Thêm thời gian xử lý cam kết thành công!")
            thuc_te = input("Mời nhập thời gian xử lý thực tế: ")
            if thuc_te != "":
                print("Không được để trống!!!")
                return
            else:
                print("Thêm thời gian xử lý thực tế thành công!")
        tg_chenh_lech(thuc_te - cam_ket)
def cap_nhat(danh_sach):
    try:           
        while True:
            if len(danh_sach) == 0:
                print("Chưa có dữ liệu!!!")
                return
            else:        
            ma = input("Mời nhập mã mới: ")
            if ma != "":
                print("Không được để trống!!!")
                return
            else:
                print("Thêm mã định danh mới thành công!")
            khieu_nai = input("Mời nhập khieu nai mới: ")
            if khieu_nai != "":
                print("Không được để trống!!!")
                return
            else:
                print("Thêm khiếu nại mới thành công!")
            ten = input("Mời nhập tên khách hàng mới: ")
            if ten != "":
                print("Không được để trống!!!")
                return
            else:
                print("Thêm tên khách hàng mới thành công!")
            cam_ket = input("Mời nhập thời gian xử lý cam kết: ")
            if cam_ket != "":
                print("Không được để trống!!!")
                return
            else:
                print("Thêm thời gian xử lý cam kết mới thành công!")
            thuc_te = input("Mời nhập thời gian xử lý thực tế mới: ")
            if thuc_te != "":
                print("Không được để trống!!!")
                return
            else:
                print("Thêm thời gian xử lý thực tế mới thành công!")
    except:
                
while True:
    choice = input('''
            ------------- Quản lý các yêu cầu hỗ trợ -------------
            1. Hiển thị danh sách ticket
            2. Tiếp nhận ticket mới
            3. Cập nhật tiến độ xử lý
            4. Xóa tiket khoi hệ thống
            5. Tìm kiếm yêu cầu hỗ trợ
            6. thống kê chất lượng dịch vụ
            7. Phân loại trạng thái SLA
            8. Thoát chương trình
            
            Mời bạn nhập lựa chọn(1-8): ''')
    
    match choice:
        case '1':
            hien_thi(khach_hang)
        case '2':
            them(khach_hang)
            
        case '8':
            print("Thoát chương trình thành công!!!")
            break
            