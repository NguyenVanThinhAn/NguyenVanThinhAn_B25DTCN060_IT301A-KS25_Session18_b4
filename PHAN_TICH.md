# Phân tích và thiết kế: thứ tự lên máy bay Vietjet

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem thứ tự lên máy bay | chọn 1 (str) | Từng dòng <stt>. <mã vé> \| <nhóm> \| ghế <ghế> | Không còn ai thì in Không còn khách chờ; không sửa danh sách check-in gốc |
| 2. Check-in hành khách | mã vé (str), nhóm (str), ghế (str) | Đã check-in <MÃ VÉ> | Mã vé phải có dạng VJ và 4 chữ số; Hành khách đã check-in: <MÃ>; Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường; Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F; Ghế <GHẾ> đã có người |
| 3. Mời khách lên máy bay | số khách k (str) | Mời lên máy bay: <mã>, <mã>, ... (và xóa khỏi danh sách chờ) | Số khách phải từ 1 đến <n> (khi k <= 0, k > n hoặc không phải số) |
| 4. Thoát | chọn 4 (str) | Còn <n> khách chờ. Tạm biệt! | Lựa chọn ngoài 1-4: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4. |

## 2. Luồng chương trình

1. Khởi tạo passengers = make_passengers() gồm 6 khách mẫu VJ1001..VJ1006.
2. Lặp vô hạn: in menu chính, đọc lựa chọn choice (bỏ khoảng trắng).
3. Nếu choice là 1: gọi boarding_order(passengers) để lấy bản chép đã xếp; nếu rỗng in Không còn khách chờ, ngược lại in từng dòng có đánh số thứ tự từ 1.
4. Nếu choice là 2: đọc mã vé, nhóm, ghế; gọi check_in để chuẩn hóa, kiểm tra định dạng và trùng lặp rồi thêm vào passengers; in Đã check-in <MÃ VÉ>.
5. Nếu choice là 3: đọc số khách k; gọi board(passengers, k_text) để xóa k khách đầu theo thứ tự ưu tiên khỏi passengers; in Mời lên máy bay: <danh sách>.
6. Nếu choice là 4: in Còn <n> khách chờ. Tạm biệt! và thoát vòng lặp.
7. Bắt ValueError ở mọi thao tác và in Lỗi: <thông báo>.

## 3. Khóa so sánh ba tiêu chí

Hàm passenger_key(passenger) trả về tuple 3 phần tử:
(rank, -row, letter)

Trong đó:
- rank = group_rank(passenger[1]): Hỗ trợ đặc biệt -> 0, SkyBoss -> 1, Thường -> 2 (tăng dần để ưu tiên nhóm đặc biệt trước).
- -row: đổi dấu số hàng (1..40 thành -1..-40) để khi so sánh tuple tăng dần thì hàng lớn đứng trước (ví dụ hàng 31 có -31 < -12 nên lên trước hàng 12).
- letter: chữ ghế A..F (tăng dần để cùng hàng thì A trước F, ví dụ 31A trước 31F).

Nhờ đổi dấu số hàng, cả ba tiêu chí (nhóm tăng, hàng giảm, chữ ghế tăng) đều quy về một phép so sánh tuple > duy nhất.

## 4. Insertion sort: giải thuật, lưu đồ, chạy tay

Giải thuật từng bước:
- B1: Chép bản mới result = [item[:] for item in passengers] để không sửa danh sách check-in gốc.
- B2: Lặp i từ 1 đến len(result) - 1:
  - Lưu current = result[i] và current_key = passenger_key(current).
  - Đặt j = i - 1.
- B3: Khi j >= 0 và passenger_key(result[j]) > current_key: dịch result[j + 1] = result[j], giảm j -= 1.
- B4: Đặt result[j + 1] = current.
- B5: Trả về result.

Lưu đồ:
Bắt đầu -> chép result = bản sao passengers
  v
Lặp i = 1 .. n-1:
  current = result[i]; j = i - 1
  Lặp khi j >= 0 và key(result[j]) > key(current):
    result[j+1] = result[j]; j -= 1
  result[j+1] = current
  v
Trả về result

Chạy tay trên 6 khách mẫu:
Ban đầu: [VJ1001(2,-12,C), VJ1002(1,-2,A), VJ1003(2,-31,F), VJ1004(0,-18,B), VJ1005(2,-31,A), VJ1006(1,-1,C)].

| Bước i | Khách chèn (khóa) | Danh sách đã xếp sau bước |
|---|---|---|
| i = 1 | VJ1002 (1, -2, A) | [VJ1002, VJ1001] |
| i = 2 | VJ1003 (2, -31, F) | [VJ1002, VJ1003, VJ1001] |
| i = 3 | VJ1004 (0, -18, B) | [VJ1004, VJ1002, VJ1003, VJ1001] |
| i = 4 | VJ1005 (2, -31, A) | [VJ1004, VJ1002, VJ1005, VJ1003, VJ1001] |
| i = 5 | VJ1006 (1, -1, C) | [VJ1004, VJ1002, VJ1006, VJ1005, VJ1003, VJ1001] |

Kết quả cuối: VJ1004 (Hỗ trợ đặc biệt, 18B), VJ1002 (SkyBoss, 2A), VJ1006 (SkyBoss, 1C), VJ1005 (Thường, 31A), VJ1003 (Thường, 31F), VJ1001 (Thường, 12C).
