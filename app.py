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
    so_luong_moi = gio_hang.get(ma_mon, 0) + so_luong
    if so_luong_moi > mon_tim_thay["con_lai"]:  # vượt quá số còn lại
        return False
    gio_hang[ma_mon] = so_luong_moi  # đã có thì cộng thêm
    return True


def xem_gio_hang():
    tong_tien = 0
    for m in mon:
        if m["ma"] in gio_hang:
            so_luong = gio_hang[m["ma"]]
            thanh_tien = m["gia"] * so_luong
            print(m["ten"], "- So luong:", so_luong, "- Thanh tien:", thanh_tien)
            tong_tien += thanh_tien
    return tong_tien  # giỏ trống thì trả về 0


def thanh_toan(tien_khach_dua):
    if len(gio_hang) == 0:  # giỏ trống
        return -1
    tong_tien = 0
    for m in mon:
        if m["ma"] in gio_hang:
            tong_tien += m["gia"] * gio_hang[m["ma"]]
    phai_tra = tong_tien + PHI_DONG_GOI
    if tien_khach_dua < phai_tra:  # không đủ tiền, giữ nguyên giỏ và số còn lại
        return -1
    for m in mon:
        if m["ma"] in gio_hang:
            m["con_lai"] -= gio_hang[m["ma"]]  # trừ số còn lại
    gio_hang.clear()  # làm trống giỏ
    return tien_khach_dua - phai_tra  # tiền thừa


if __name__ == "__main__":
    print("Đặt món căng tin")