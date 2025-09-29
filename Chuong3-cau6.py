def doc_so_hai_chu_so(n):
    if not (0 <= n <= 99):
        return "Số nhập phải có tối đa 2 chữ số (từ 0 đến 99)."
    chu_so = {
        0: "không", 1: "một", 2: "hai", 3: "ba", 4: "bốn",
        5: "năm", 6: "sáu", 7: "bảy", 8: "tám", 9: "chín"
    }
    
    if n < 10:
        return chu_so[n].capitalize() 
    hang_chuc = n // 10
    hang_don_vi = n % 10
    
    ket_qua = ""
    if hang_chuc == 1:
        ket_qua += "Mười"
    else:
        ket_qua += chu_so[hang_chuc].capitalize() + " mươi"
    if hang_don_vi == 0:
        pass
    elif hang_don_vi == 1:
        if hang_chuc > 1:
            ket_qua += " mốt"
        else:
            ket_qua += " một"
    elif hang_don_vi == 5:
        ket_qua += " lăm"
    else:
        ket_qua += " " + chu_so[hang_don_vi]

    return ket_qua

cac_so_can_kiem_tra = [35, 5, 10, 11, 21, 25, 48, 99, 0, 70]

print("--- Kết quả Đọc Số ---")
for so in cac_so_can_kiem_tra:
    doc_chu = doc_so_hai_chu_so(so)
    print(f"n={so:<2} => {doc_chu}")
