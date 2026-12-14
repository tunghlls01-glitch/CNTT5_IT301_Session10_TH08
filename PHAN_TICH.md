# Phân tích công thức khuyến mãi Haravan

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem giá | Chọn `1` | In công thức, mã, tên, giá gốc và giá mới của từng sản phẩm. | Nếu lần đổi trước bị lỗi thì vẫn hiện giá theo công thức cũ. |
| 2. Đổi công thức | Công thức (chuỗi) | Nhập `gia  90 * 100 /` thì in `Đã áp dụng: gia 90 * 100 /`. | Với `gia 200000 -`, báo `Lỗi: Giá sau khuyến mãi của SP03 bị âm` và giữ công thức cũ. |
| 3. Thử công thức | Giải pháp 1 hoặc 2, công thức (chuỗi), giá gốc (số nguyên) | Với `gia 3 + 2 * 1 - 4 /` và giá 1.000, in `Kết quả: 501đ`. | Chọn sai thì in `Lựa chọn không hợp lệ.` Giá nhập sai thì in `Lỗi: Giá gốc phải là số nguyên không âm`. |
| 4. Đo thời gian | Chọn `4` | In thời gian của hai cách với 1.000, 2.000 và 4.000 toán tử. | Không cần nhập thêm. |
| 5. Thoát | Chọn `5` | In `Đã lưu công thức. Tạm biệt!` rồi dừng. | Không có. |

- Ở mục 2 và 3, công thức trống, `gia +`, `1 2`, `+`, `%` hoặc `-5` đều báo `Lỗi: Biểu thức không hợp lệ`.
- `1 0 / +` gặp phép chia trước nên báo `Lỗi: Không chia được cho 0`. Với `1 + 0 /`, dấu cộng thiếu một số nên báo `Lỗi: Biểu thức không hợp lệ`.
- Chọn sai menu chính thì in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`

## 2. Luồng chương trình
1. Tạo shop có 3 sản phẩm và công thức ban đầu là `gia`.
2. In menu, nhập lựa chọn rồi dùng `match case` để chạy chức năng.
3. Khi đổi công thức, tính thử cho cả 3 sản phẩm. Chỉ lưu khi tất cả đều tính được và giá không âm. Mục thử công thức không làm thay đổi giá của shop.
4. Làm xong hoặc nhập sai thì quay lại menu. Chọn 5 để thoát.

## 3. Hai giải pháp

### Giải pháp 1
Tìm toán tử đầu tiên, tính với hai số đứng trước nó rồi thay cả ba phần bằng kết quả.

Mã giả
```text
Tách công thức thành danh sách, thay gia bằng giá gốc
Khi còn toán tử:
    Tìm toán tử đầu tiên từ trái sang phải
    Nếu phía trước có ít hơn 2 số thì báo lỗi
    Tính kết quả và ghép lại danh sách
Nếu còn đúng 1 số thì trả về số đó, ngược lại báo lỗi
```
Chạy tay với `gia = 1000`
```text
1000 3 + 2 * 1 - 4 /
1003 2 * 1 - 4 /
2006 1 - 4 /
2005 4 /
501
```
Với n phần tử, mỗi lần tính xong danh sách ngắn đi 2 phần tử. Mỗi lượt có thể phải duyệt gần hết danh sách. Các danh sách ghép lại dài n − 2, n − 4, …, 1. Tổng số phần tử duyệt và chép là O(n²).

### Giải pháp 2
Dùng Stack. Gặp số thì thêm vào Stack. Gặp toán tử thì lấy b ra trước, lấy a ra sau rồi tính a với b. Vì vậy `5 3 -` ra 2 và `10 3 /` ra 3.

Mã giả
```text
Tạo Stack rỗng
Duyệt từng phần của công thức đã thay gia bằng giá gốc:
    Nếu là số thì push số đó
    Nếu là toán tử:
        Nếu Stack có ít hơn 2 số thì báo lỗi
        b = pop(), a = pop()
        push(kết quả của a và b theo toán tử)
Nếu còn đúng 1 số thì trả về số đó, ngược lại báo lỗi
```
Chạy tay với `gia = 1000`, đỉnh Stack ở bên phải.

| Đọc | 1000 | 3 | + | 2 | * | 1 | - | 4 | / |
|---|---|---|---|---|---|---|---|---|---|
| Stack | [1000] | [1000, 3] | [1003] | [1003, 2] | [2006] | [2006, 1] | [2005] | [2005, 4] | [501] |

Duyệt n phần tử một lần. Mỗi số được thêm một lần, mỗi toán tử lấy ra 2 số rồi thêm 1 kết quả. Không phải chép lại cả danh sách nên thời gian là O(n).

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ ở 4.000 toán tử | O(n²), 136,0 ms | O(n), 4,7 ms |
| Bộ nhớ phụ | O(n) để ghép danh sách mới | O(n) để lưu các số trong Stack |
| Độ dễ đọc | Dễ hình dung từng phép tính | Cần nhớ thứ tự lấy hai số |
| Dễ bảo trì | Dễ nhầm vị trí cắt danh sách | Chỉ cần xử lý hai trường hợp số và toán tử |
| Phù hợp công thức dài | Chậm do phải ghép lại nhiều lần | Phù hợp vì chỉ duyệt một lượt |

Đo bằng chức năng 4 trên Windows 11, Intel Core i7-13620H, Python 3.12.10. Trong bảng đo, n là số toán tử. Công thức `gia` thêm n lần `1 +` có 2n + 1 phần tử.

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 1.000 | 7,8 | 1,4 |
| 2.000 | 30,9 | 2,4 |
| 4.000 | 136,0 | 4,7 |

Chọn giải pháp 2 vì hai cách cho cùng kết quả nhưng Stack tính nhanh hơn khi công thức dài.
