import random
bando = [
    [1, 0, 1, 0],
    [0, 0, 0, 1],
    [1, 1, 0, 0],
    [0, 1, 1, 0]
]

print("BẢN ĐỒ LÚC CHƯA DỌN:")
for hang in bando:
    print(hang)
cac_o_da_qua = set()
def tim_duong_thong_minh(x, y, bo_nho):
    huong_co_the_di = []
    if x < 3: huong_co_the_di.append(('Xuong', x + 1, y))
    if x > 0: huong_co_the_di.append(('Len', x - 1, y))
    if y < 3: huong_co_the_di.append(('Phai', x, y + 1))
    if y > 0: huong_co_the_di.append(('Trai', x, y - 1))

    # Lọc ra những ô CHƯA TỪNG ĐI QUA
    huong_chua_di = [huong for huong in huong_co_the_di if (huong[1], huong[2]) not in bo_nho]


    if len(huong_chua_di) > 0:
        return random.choice(huong_chua_di)
    else:
        return random.choice(huong_co_the_di)

x = 0
y = 0

print("\n--- ROBOT THÔNG MINH BẮT ĐẦU CHẠY ---")

for buoc in range(30):

    cac_o_da_qua.add((x, y))

    print(f"\nBước {buoc + 1}: Robot ở ô ({x}, {y})")

    if bando[x][y] == 1:
        print(" -> Gặp BỤI! Đang hút... (Đổi thành 0)")
        bando[x][y] = 0

    else:

        huong_da_chon = tim_duong_thong_minh(x, y, cac_o_da_qua)
        ten_huong, toa_do_x_moi, toa_do_y_moi = huong_da_chon

        print(f" -> Ô SẠCH. Đã nhớ các ô cũ. Quyết định đi: {ten_huong} sang ({toa_do_x_moi}, {toa_do_y_moi})")
        x = toa_do_x_moi
        y = toa_do_y_moi

for hang in bando:
    print(hang)