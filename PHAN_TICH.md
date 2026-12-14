Phân tích và thiết kế: Quay lại, Tiến tới VnExpress

1. Input và Output của từng chức năng
Chức năng 1: Xem bài đang đọc
Đầu vào là trạng thái reader hiện tại; in ra Đang đọc kèm mã bài current.

Chức năng 2: Mở bài
Đầu vào là chuỗi mã bài dạng A kèm 3 chữ số.
Hợp lệ: đưa bài đang đọc vào back, đặt current sang bài mới, xóa sạch forward và in Đang đọc bài mới.
Bẫy: mã sai dạng báo Lỗi: Mã bài phải có dạng A và 3 chữ số; mở lại đúng bài đang đọc báo Lỗi: Bạn đang đọc bài mã; mở bài mới sau khi quay lại sẽ xóa sạch danh sách tiến tới; khi back đủ 5 bài thì bài cũ nhất tự rơi ra và bài vừa đọc luôn được giữ.

Chức năng 3: Quay lại
Đưa bài đang đọc vào forward, lấy bài gần nhất ở cuối back làm current và in Đang đọc bài mới.
Bẫy khi back rỗng: báo Lỗi: Không có bài để quay lại.

Chức năng 4: Tiến tới
Đưa bài đang đọc vào back, lấy bài trên đỉnh forward làm current và in Đang đọc bài mới.
Bẫy khi forward rỗng: báo Lỗi: Không có bài để tiến tới.

Chức năng 5: Xem lịch sử
Menu phụ chọn 1 xem danh sách quay lại hoặc 2 xem danh sách tiến tới, bài sẽ tới trước đứng trước, không làm đổi back và forward; nếu rỗng in trống; menu phụ sai in Lựa chọn không hợp lệ.

Menu chính: Chọn chức năng từ 1 đến 6
Hợp lệ: từ 1 đến 5 thực hiện chức năng tương ứng, 6 in Cảm ơn bạn đã đọc VnExpress! rồi thoát.
Bẫy: lựa chọn sai in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6. và hỏi lại.

2. Luồng chương trình
Bước 1: Tạo reader ban đầu với current là A100, back là deque tối đa 5 phần tử, forward là list rỗng.
Bước 2: Lặp vô hạn, gọi show_menu và đọc lựa chọn từ bàn phím.
Bước 3: Rẽ nhánh theo lựa chọn 1 đến 5 hoặc thoát ở 6; lỗi ValueError được bắt lại để in thông báo rồi tiếp tục lặp.

3. Trạng thái sau từng thao tác của màn hình mẫu
Ban đầu: current là A100, back rỗng, forward rỗng.
Chọn 3 quay lại: báo Lỗi Không có bài để quay lại; current vẫn là A100, back rỗng, forward rỗng.
Chọn 2 mở a201: current thành A201, back có A100, forward rỗng.
Chọn 2 mở A202: current thành A202, back có A100 và A201, forward rỗng.
Chọn 2 mở lại A202: báo Lỗi Bạn đang đọc bài A202; current vẫn là A202, back có A100 và A201, forward rỗng.

4. Lý do dùng deque có giới hạn và Big-O
Xóa phần tử đầu list bằng pop tại vị trí 0 mỗi lần đầy tốn O n vì phải dồn toàn bộ các phần tử phía sau sang trái, đồng thời dễ viết nhầm đầu cuối làm xóa nhầm bài vừa đọc thay vì bài cũ nhất.
Khi dùng deque có maxlen bằng 5, lúc đã đủ 5 phần tử mà gọi append thêm vào cuối thì phần tử cũ nhất ở đầu bên trái tự động bị đẩy bỏ ngay lập tức, luôn giữ 5 bài vừa đọc gần nhất.
Big-O thời gian: visit, go_back, go_forward đều đạt O 1; history tốn O k với k là độ dài danh sách tối đa 5 nên cũng coi là hằng số O 1.
