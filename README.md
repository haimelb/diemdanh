# Điểm danh dã ngoại lớp 10 Anh 1

Trang web một file (`index.html`) để điểm danh trên điện thoại: chọn Lên xe, Ở lại đêm hoặc Về, chọn chuyến, rồi chạm vào từng người để tick có mặt.

Kho này **công khai** nên **không chứa danh sách người đi** (tên, số điện thoại). `index.html` ở đây có danh sách trống.

## Tạo bản có danh sách (làm ở máy riêng, không đưa lên kho)
```
python3 gen.py people.json "26/12 08:57"
```
`people.json` có dạng `{"rows":[{"name","role","family","phone","up","sleep","back"}]}`. Mã mỗi người lấy từ họ tên và tên con, nên tick cũ giữ nguyên khi cập nhật danh sách.
