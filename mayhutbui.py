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
def tim_duong(x, y):
    duong_di = []
    if x < 3: duong_di.append('Xuong')
    if x > 0: duong_di.append('Len')
    if y < 3: duong_di.append('Phai')
    if y > 0: duong_di.append('Trai')
    return duong_di

x = 0  # Hàng xuất phát
y = 0  # Cột xuất phát

print("\n--- ROBOT BẮT ĐẦU CHẠY ---")

for buoc in range(10):
    print(f"\nBước {buoc + 1}: Robot ở ô ({x}, {y})")
    if bando[x][y] == 1:
        print(" -> Gặp BỤI! Đang hút... (Đổi thành 0)")
        bando[x][y] = 0

    else:
        huong_co_the_di = tim_duong(x, y)
        huong_da_chon = random.choice(huong_co_the_di)
        print(f" -> Ô SẠCH. Chuyển sang ô: {huong_da_chon}")

        # Đổi tọa độ x, y để sang ô mới
        if huong_da_chon == 'Len':   x = x - 1
        if huong_da_chon == 'Xuong': x = x + 1
        if huong_da_chon == 'Trai':  y = y - 1
        if huong_da_chon == 'Phai':  y = y + 1

for hang in bando:
    print(hang)