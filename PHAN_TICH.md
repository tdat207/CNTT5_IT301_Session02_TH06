# Phân tích và thiết kế: sổ quỹ Circle K

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (2 cách xem) | chọn cách xem (str), số giao dịch k (str) | toàn bộ sổ kèm số dư hoặc k giao dịch gần nhất | k <= 0 hoặc không phải số báo Lỗi: Số giao dịch phải là số nguyên dương |
| 2 | loại THU/CHI (str), số tiền (str) | Đã ghi MÃ. Số dư: ... | sai loại, tiền <= 0 hoặc chi lớn hơn số dư đều báo Lỗi và giữ nguyên sổ |
| 3 (2 báo cáo) | chọn báo cáo (str) | tổng thu/chi/số dư hoặc top 3 khoản chi | bằng nhau giữ thứ tự sổ, chưa có khoản chi báo Chưa có khoản chi nào. |
| 4 | không nhập | bảng thời gian tính số dư và getsizeof với 20.000, 40.000, 80.000 | không có |
| Menu chính, menu phụ | số lựa chọn (str) | chạy chức năng tương ứng, chọn 5 thì thoát | menu chính sai: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. / menu phụ sai: Lựa chọn không hợp lệ. |

## 2. Luồng chương trình

1. Khởi tạo sổ quỹ mẫu bằng make_book() với quỹ đầu ca 2.000.000đ.
2. Vòng lặp menu: in menu chính, nhập lựa chọn 1 đến 5.
3. Gọi hàm xử lý từng chức năng, bắt ValueError để in Lỗi mà không dừng chương trình.
4. Chọn 5 thì in số dư chốt ca rồi thoát.

## 3. Hai cách tính số dư từng dòng

| Cách | Số phép cộng với n giao dịch | Big-O | Ước tính với 40.000 |
|---|---|---|---|
| Cộng lại từ đầu cho mỗi dòng | 1 + 2 + ... + n = n * (n + 1) / 2 | O(n^2) | khoảng 800 triệu phép cộng (mất hàng chục giây) |
| Một lượt duyệt | n | O(n) | 40.000 phép cộng (dưới 0.01 giây) |

## 4. Số đo trên máy của bạn

Phiên bản Python, máy đo: Python 3.14, máy Windows

| n | Tính số dư (ms) | getsizeof list sổ (byte) |
|---|---|---|
| 20.000 | 0.61 | 173016 |
| 40.000 | 0.98 (x1.6) | 351064 |
| 80.000 | 2.23 (x2.3) | 711960 |

Nhận xét:
Khi n tăng gấp đôi thì thời gian tính số dư và kích thước getsizeof của list đều tăng khoảng 2 lần (khớp O(n)). sys.getsizeof(book) chỉ tính bộ nhớ của bản thân list ngoài (mảng con trỏ tới các phần tử), không tính dung lượng bên trong các list con giao dịch.
