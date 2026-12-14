PHI_DONG_GOI = 6000

mon = [
    {"ma": "M01", "ten": "Bánh mì", "gia": 15000, "con_lai": 10},
    {"ma": "M02", "ten": "Cơm gà", "gia": 35000, "con_lai": 5},
    {"ma": "M03", "ten": "Trà đá", "gia": 5000, "con_lai": 20},
]

gio_hang = {}  # mã món -> số lượng trong giỏ


def them_vao_gio(ma_mon, so_luong):
    mon_tim_thay = None
    for m in mon:
        if m["ma"] == ma_mon:
            mon_tim_thay = m
            break
    if mon_tim_thay is None:  # món không tồn tại
        return False
    gio_hang[ma_mon] = gio_hang.get(ma_mon, 0) + so_luong  # đã có thì cộng thêm
    return True


def xem_gio_hang():
    pass


def thanh_toan(tien_khach_dua):
    pass


if __name__ == "__main__":
    print("Đặt món căng tin")