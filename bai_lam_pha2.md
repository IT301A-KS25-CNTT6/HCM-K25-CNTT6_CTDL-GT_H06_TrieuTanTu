# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 06
- **Họ tên:** Triệu Tấn Tú
- **Lớp:** CNTT6
- **Link repository:** https://github.com/IT301A-KS25-CNTT6/HCM-K25-CNTT6_CTDL-GT_H06_TrieuTanTu
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):** Gemini
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:** https://share.gemini.google/aydjqALW3NE8

## 4.6. Hội viên rời hàng chờ

> Chấm trực tiếp trên file fitzone/hang_doi.py (phương thức roi_hang).

- [x] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file fitzone/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
PS C:\Users\ADMIN\Downloads\starter-kit\HCM-K25-CNTT6_CTDL-GT_H06_TrieuTanTu\fitzone> python -m pytest -q test_roi_hang.py
..                                                                                                                                   [100%]
2 passed in 0.01s

```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
(
    PS C:\Users\ADMIN\Downloads\starter-kit> & 'C:\Users\ADMIN\AppData\Local\Programs\Python\Python314\python.exe' 'c:\Users\ADMIN\Downloads\starter-kit\HCM-K25-CNTT6_CTDL-GT_H06_TrieuTanTu\fitzone\kiem_chung.py'
TH1. Hàng rỗng, gọi roi_hang("GY-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có GY-111, hội viên đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng GY-111, GY-222, GY-333; hội viên cuối rời hàng, sau đó thêm GY-444
   roi_hang trả True; to_list() = ['GY-111', 'GY-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm GY-444: to_list() = ['GY-111', 'GY-222', 'GY-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng GY-111, GY-222; gọi roi_hang("GY-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['GY-111', 'GY-222']; size() = 2; head is None: False; tail is None: False
PS C:\Users\ADMIN\Downloads\starter-kit> 
)

```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng | Đúng| |
| TH2. Hàng chỉ có 1 hội viên, hội viên đó rời hàng |Đúng | |
| TH3. Hội viên cuối rời hàng, sau đó thêm 1 hội viên mới |Đúng | |
| TH4. Mã hội viên không có trong hàng |Đúng| |

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value |O(n) |Trường hợp xấu nhất phải duyệt tuần tự qua toàn bộ $n$ node từ đầu đến cuối hàng đợi nếu hội viên nằm ở cuối hàng hoặc không tồn tại. |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) |O(1) | Chỉ cần thay đổi con trỏ next của node đứng trước (và cập nhật tail nếu gỡ node cuối) bằng số phép gán hằng số.|

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Không giảm, độ phức tạp xấu nhất của cả phương thức roi_hang vẫn là O(n). Danh sách liên kết đôi chỉ giúp lấy node đứng trước trong O(1) khi đã có sẵn tham chiếu tới node cần xóa, còn bước đầu tiên vẫn phải duyệt tuần tự tối đa n phần tử từ đầu hàng để tìm node mang giá trị value.
