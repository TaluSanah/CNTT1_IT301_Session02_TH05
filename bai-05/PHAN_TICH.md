# Phân tích và thiết kế: nhật ký quẹt thẻ Viettel Tower

## 1. Input / Output


| Chức năng            | Dữ liệu nhập                 | Kết quả                                      | Thông báo lỗi                                            |
| ---------------------- | ------------------------------- | ---------------------------------------------- | ----------------------------------------------------------- |
| 1. Xem nhật ký       | logs (list)                     | Danh sách lượt quẹt                        | Nhật ký trống                                            |
| 2. Thêm lượt quẹt  | Mã thẻ, giờ quẹt            | Ghi nhận thành công                         | Mã thẻ sai, giờ sai, giờ quẹt sớm hơn lượt trước |
| 3. Tra cứu            | Mã thẻ, số lượt gần nhất | Số lượt quẹt, danh sách lượt gần nhất | Dữ liệu không hợp lệ                                   |
| 4. Thống kê          | logs (list)                     | Giờ đông nhất và số lượt               | Nhật ký trống                                            |
| Menu chính, menu phụ | Lựa chọn                      | Thực hiện chức năng                        | Lựa chọn không hợp lệ                                  |

## 2. Luồng chương trình

* Khởi tạo nhật ký bằng make\_logs().
* Hiển thị menu chính.
* Người dùng chọn chức năng.
* Thực hiện xem nhật ký, thêm lượt quẹt, tra cứu hoặc thống kê.
* Nếu có lỗi, hiển thị thông báo.
* Quay lại menu, chọn 0 để thoát.

## 3. Big-O


| Thao tác     | Thời gian     | Bộ nhớ phụ | Lý do                                  |
| ------------- | -------------- | ------------- | --------------------------------------- |
| latest        | O(k)           | O(k)          | Lấy k lượt gần nhất                |
| add\_swipe    | O(1)           | O(1)          | Kiểm tra và thêm cuối list          |
| count\_card   | O(n)           | O(1)          | Duyệt nhật ký                        |
| busiest\_hour | O(n)           | O(1)          | Duyệt nhật ký và dùng 24 bộ đếm |
| benchmark     | O(n × number) | O(n)          | Tạo dữ liệu và đo thời gian       |



## 4. Số đo trên máy của bạn

Phiên bản Python, máy đo:


| n      | Đếm lượt một thẻ (ms) | Giờ đông nhất (ms) |
| ------ | --------------------------- | ---------------------- |
| 20.000 | Điền kết quả đo        | Điền kết quả đo   |
| 40.000 | Điền kết quả đo        | Điền kết quả đo   |
| 80.000 | Điền kết quả đo        | Điền kết quả đo   |

Nhận xét:

* Số lượt quẹt càng tăng thì thời gian đếm thẻ càng tăng.
* Đếm lượt một thẻ có độ phức tạp O(n).
* Tìm giờ đông nhất cũng có độ phức tạp O(n).
* busiest\_hour chỉ dùng 24 bộ đếm nên tiết kiệm bộ nhớ.
