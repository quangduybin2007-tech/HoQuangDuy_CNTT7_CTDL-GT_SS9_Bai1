# Phân tích và thiết kế: thông báo Tiki

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem mới nhất | `k_text` (str biểu diễn số nguyên dương) | Các dòng đánh số từ 1; ví dụ `1. TK1003 đã xác nhận` | k > size: in tất cả; bảng rỗng: không in dòng nào; k sai: `Lỗi: Số thông báo phải là số nguyên dương` |
| 2. Thêm thông báo | `text` (str, sau strip dài 1–60 ký tự) | `Đã thêm. Có 6 thông báo.` khi bảng mẫu thêm thành công | Trống hoặc dài quá 60: `Lỗi: Thông báo phải có từ 1 đến 60 ký tự`; không đổi bảng |
| 3. Xem theo thứ tự | `i_text` (str biểu diễn số nguyên trong 1..size) | Nội dung thông báo thứ i, mới nhất là 1 | Ví dụ size = 6: `Lỗi: Thứ tự phải từ 1 đến 6`; nếu bảng rỗng: `Lỗi: Thứ tự phải từ 1 đến 0` |
| 4. Đo so sánh | Lựa chọn phụ (str: 1 hoặc 2) | Bảng n, thời gian list và danh sách liên kết (ms) | Menu phụ sai: `Lựa chọn không hợp lệ.`; đọc theo vị trí phải dựng dữ liệu ngoài phép đo |
| 5. Thoát | `"5"` | `Cảm ơn bạn đã mua sắm trên Tiki!` | Kết thúc vòng lặp |
| Menu chính | Lựa chọn (str) | Gọi chức năng 1–5 | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

Hàm nghiệp vụ không nhập hoặc in trực tiếp:

| Hàm | Đầu vào | Đầu ra |
|---|---|---|
| `add_first(value)` | Giá trị node | None; tăng size, cập nhật head |
| `get(index)` | int, chỉ số từ 0 | Giá trị node; ngoài phạm vi: IndexError với thông báo `Chỉ số ngoài phạm vi` |
| `push(feed, text)` | NoticeFeed, str | Chuỗi đã chuẩn hóa; dữ liệu sai: ValueError |
| `latest(feed, k_text)` | NoticeFeed, str | List chứa tối đa k giá trị; rỗng trả [] |
| `notice_at(feed, i_text)` | NoticeFeed, str | Giá trị ở chỉ số i-1; sai báo ValueError |
| `bench_front(sizes, number=1)` | Dãy kích thước, số lần đo | List tuple (n, ms list, ms liên kết) |
| `bench_index(sizes, probes=200, number=1)` | Dãy kích thước, số vị trí, số lần đo | List tuple tương tự |

## 2. Luồng chương trình

```text
Khởi tạo feed bằng make_feed() một lần
Lặp:
    Hiển thị menu và đọc lựa chọn
    Thử:
        1: nhập k, gọi latest, in từng dòng có số thứ tự
        2: nhập nội dung, gọi push, in size mới
        3: nhập i, gọi notice_at, in nội dung
        4: đọc menu phụ
           1: bench_front(10000, 20000, 40000)
           2: bench_index(2000, 4000, 8000)
           Khác: báo lựa chọn không hợp lệ, quay lại menu
           In bảng thời gian
        5: in lời cảm ơn, thoát
        Khác: báo lỗi menu
    Nếu ValueError: in Lỗi: <thông báo>, quay lại menu
```

Minh họa thêm đầu:

```text
Trước: head -> A -> B -> None    size = 2
Tạo node C, C.next = head
Sau:   head -> C -> A -> B -> None    size = 3
```

Đọc thứ i (đếm từ 1): chuyển thành index = i - 1; bắt đầu ở head, đi qua index liên kết. Lấy k thông báo bằng một lượt duyệt từ head, không gọi get lặp lại. Feed không dùng list để chứa node; list kết quả và list đối chứng chỉ phục vụ các chức năng tương ứng.

## 3. Big-O

| Thao tác | list | Danh sách liên kết | Lý do |
|---|---|---|---|
| Thêm vào đầu | O(n) | O(1) | insert(0) dịch n tham chiếu hiện có; liên kết đơn chỉ tạo node, đổi head và tăng size |
| Đọc vị trí i | O(1) | O(i+1), xấu nhất O(n) | List truy cập ô theo chỉ số; liên kết phải đi i bước từ head (i ở đây đếm từ 0) |

Thêm n phần tử từ rỗng: list dịch tổng cộng n(n-1)/2 tham chiếu, O(n²); liên kết O(n). Đọc p vị trí rải đều: list O(p), liên kết O(pn) khi p >= 2 và các vị trí trải hết bảng; với p=200 cố định, tương ứng O(1) và O(n) theo n. Lấy k thông báo đầu bằng latest: O(min(k,n)) thời gian và bộ nhớ kết quả; ngoài kết quả chỉ O(1). Cả hai cấu trúc lưu n giá trị với O(n) bộ nhớ, nhưng node liên kết có thêm chi phí đối tượng và tham chiếu next.

## 4. Số đo trên máy bạn

Môi trường đo tham khảo: CPython 3.13.5, Linux x86_64, AMD EPYC 9V74. Dùng timeit, trung bình 3 lượt đo cho mỗi cấu trúc, đơn vị ms. Thời gian dựng chuỗi dữ liệu không tính vào phép đo. Phép đo thêm đầu dựng cấu trúc rỗng mỗi lần; phép đọc chuẩn bị cả hai cấu trúc và 200 chỉ số trước khi tính giờ. Menu mặc định đo 1 lượt theo chữ ký hàm. Số liệu này là từ môi trường thực thi của trợ lý, không phải máy cá nhân của sinh viên; cần đo lại trên máy của mình.

| Phép đo | n | list (ms) | Danh sách liên kết (ms) | Tỷ lệ list so với n trước | Tỷ lệ liên kết so với n trước |
|---|---:|---:|---:|---:|---:|
| Thêm vào đầu | 10,000 | 10.109463 | 1.614868 | — | — |
| Thêm vào đầu | 20,000 | 43.245933 | 3.001373 | 4.28 | 1.86 |
| Thêm vào đầu | 40,000 | 163.660223 | 7.243207 | 3.78 | 2.41 |
| Đọc 200 vị trí | 2,000 | 0.003362 | 2.963088 | — | — |
| Đọc 200 vị trí | 4,000 | 0.003315 | 5.943129 | 0.99 | 2.01 |
| Đọc 200 vị trí | 8,000 | 0.006236 | 12.720636 | 1.88 | 2.14 |

Nhận xét: thêm đầu list tăng khoảng 4 lần khi n gấp đôi, phù hợp O(n²) cho cả n thao tác. Thêm đầu liên kết tăng gần 2 lần, phù hợp O(n). Đọc 200 vị trí bằng liên kết tăng gần 2 lần, phù hợp O(n); thời gian list rất nhỏ nên tỷ lệ thực đo dao động do nhiễu, không thể kết luận tăng tuyến tính theo n. Lý thuyết với số vị trí cố định cho list là O(1) theo n.

Kiểm thử độc lập: 6/6 nhóm đạt gồm add_first/get, nghiệp vụ và lỗi, không dùng list trong lớp, hai phép đo, xu hướng đọc vị trí, và CLI với chuỗi thao tác mẫu. Chưa chạy chính file kiem_tra.py vì môi trường không tải được file gốc vào thư mục thực thi.

## 5. Kết luận

- Màn hình thông báo mới nhất và nhận thông báo liên tục: chọn danh sách liên kết đơn nếu chủ yếu thêm vào đầu và duyệt tuần tự vài thông báo đầu. Chi phí thêm không tăng theo độ dài bảng.
- Màn hình thường xuyên đọc thông báo theo vị trí bất kỳ: chọn list Python nếu nhu cầu thêm đầu ít hơn, vì truy cập chỉ số trực tiếp nhanh hơn nhiều.
- Không có cấu trúc tối ưu cho mọi thao tác. Lựa chọn thực tế phụ thuộc tần suất đọc và ghi, chi phí bộ nhớ và nhu cầu cập nhật. Có thể cân nhắc cấu trúc khác nếu cả hai thao tác đều quan trọng, nhưng bài tập chỉ so sánh hai cấu trúc nêu trên.
