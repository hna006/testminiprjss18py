players = [
    {
        "ma": "CT001",
        "ten": "Nguyen Quang Hai",
        "so_tran": 20,
        "ban_thang": 10,
        "kien_tao": 5
    },
    {
        "ma": "CT002",
        "ten": "Nguyen Tien Linh",
        "so_tran": 18,
        "ban_thang": 12,
        "kien_tao": 3
    },
    {
        "ma": "CT003",
        "ten": "Do Hung Dung",
        "so_tran": 22,
        "ban_thang": 4,
        "kien_tao": 8
}]
def showct():
    if not players:
        print("Danh sách cầu thủ trống")
    else:
        print("Danh sách cầu thủ")
        for i, ct in enumerate(players,1):
            print(f"{i} Mã CT:{ct['ma']} | Họ Tên: {ct['ten']} |"
                f" Số trận đá: {ct['so_tran']} | Số bàn thắng:{ct['ban_thang']} |"
                f" Kiến tạo bàn: {ct['kien_tao']}")
def addct():
    ma =input("Nhập mã cầu thủ: ")
    ten =input("Nhập họ tên: ")
    so_tran =int(input("Nhập số trận: "))
    ban_thang =int(input("Nhập số bàn thắng: "))
    kien_tao =int(input("Nhập số kiến tạo: "))
    new_ct = {
        "ma": ma,
        "ten": ten,
        "so_tran": so_tran,
        "ban_thang": ban_thang,
        "kien_tao": kien_tao
    }
    players.append(new_ct)
    print("Đã thêm cầu thủ mới thành công!")
def deletect():
    ma = input("Nhập mã cầu thủ cần xóa: ")
    for ct in players:
        if ct["ma"] ==ma:
            confirm =input(f"Bạn có chắc muốn xóa cầu thủ {ct['ten']} không?(y/n): ")
            if confirm.lower()=="y":
                players.remove(ct)
                print("Đã xóa cầu thủ thành công!")
            else:
                print("Hủy thao tác xóa.")
            return 
    print("Không tìm thấy cầu thủ với mã này.")
def searchct():
    key =input("Nhập mã hoặc tên cầu thủ cần tìm: ").lower()
    found = []
    for ct in players:
        if ct["ma"].lower() == key:
            found.append(ct)
        elif key in ct["ten"].lower():
            found.append(ct)
    if found:
        print("Kết quả tìm kiếm:")
        for ct in found:
            print(f"Mã CT:{ct['ma']} | Họ Tên:{ct['ten']} | "
                  f"Số trận:{ct['so_tran']} | Bàn thắng:{ct['ban_thang']} | "
                  f"Kiến tạo:{ct['kien_tao']}")
    else:
        print("Không tìm thấy cầu thủ phù hợp.")
while True:
    print("""
        =====QUẢN LÝ CẦU THỦ====
    1.Hiển thị danh sách cầu thủ
    2.Tiếp nhận cầu thủ mới
    3.Cập nhập thông tin và chỉ số
    4.Xóa cầu thủ 
    5.Tìm kiếm cầu thủ
    6.Thống kê phân loại phong độ
    7.Thoát chương trình  """)
    choice=input("Nhập lựa chọn từ 1 đến 8: ")
    match choice:
        case "1":
            showct()
        case "2":
            addct()
        case "4":
            deletect()
        case "5":
            searchct()
        case "8":
            print("Kết thúc chương trình.")
            break