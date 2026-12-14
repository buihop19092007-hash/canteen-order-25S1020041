PHI_DONG_GOI = 2000

mon = [
    {"ma": "M01", "ten": "Bánh mì", "gia": 15000, "con_lai": 10},
    {"ma": "M02", "ten": "Cơm gà", "gia": 35000, "con_lai": 5},
    {"ma": "M03", "ten": "Trà đá", "gia": 5000, "con_lai": 20},
]

gio_hang = {}  # mã món -> số lượng trong giỏ


def them_vao_gio(ma_mon, so_luong):
    if so_luong <= 0:
        return False
    for item in mon:
        if item["ma"] == ma_mon:
            so_luong_moi = gio_hang.get(ma_mon, 0) + so_luong
            if so_luong_moi > item["con_lai"]:
                return False
            gio_hang[ma_mon] = so_luong_moi
            return True
    return False


def xem_gio_hang():
    if not gio_hang:
        return 0
    tong_tien = 0
    for ma_mon, so_luong in gio_hang.items():
        for item in mon:
            if item["ma"] == ma_mon:
                thanh_tien = item["gia"] * so_luong
                print(f"{item['ten']} | SL: {so_luong} | Thành tiền: {thanh_tien}")
                tong_tien += thanh_tien
                break
    return tong_tien


def thanh_toan(tien_khach_dua):
    tong_mon = xem_gio_hang()
    if tong_mon == 0:
        print("Giỏ hàng trống, không thể thanh toán.")
        return False
    tong_can_tra = tong_mon + PHI_DONG_GOI
    if tien_khach_dua < tong_can_tra:
        print(f"Không đủ tiền. Cần thanh toán: {tong_can_tra} (gồm phí đóng gói {PHI_DONG_GOI}).")
        return False
    for ma_mon, so_luong in gio_hang.items():
        for item in mon:
            if item["ma"] == ma_mon:
                item["con_lai"] -= so_luong
                break
    tien_thua = tien_khach_dua - tong_can_tra
    gio_hang.clear()
    print(f"Thanh toán thành công! Tổng: {tong_can_tra} | Tiền thừa: {tien_thua}")
    return True


if __name__ == "__main__":
    print("Đặt món căng tin")
