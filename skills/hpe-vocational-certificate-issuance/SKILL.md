---
name: hpe-vocational-certificate-issuance
description: >-
  Kích hoạt khi: Trung tâm ngoại ngữ, tin học, cơ sở giáo dục nghề nghiệp (sơ cấp nghề, đào tạo ngắn hạn) thực hiện cấp chứng chỉ, chứng nhận hoàn thành cho học viên. Thiết lập quy trình quản lý phôi văn bằng, chứng chỉ, lập sổ gốc cấp phát, quy định in ấn - bảo mật - hủy bỏ phôi hỏng và chế độ báo cáo định kỳ cho Sở GD&ĐT hoặc cơ quan quản lý giáo dục nghề nghiệp. Đầu ra: Quy chế nội bộ về quản lý, bảo mật và cấp phát phôi chứng chỉ, sổ gốc.
---

# Quản lý phôi chứng chỉ, sổ cấp bằng và báo cáo cơ quan giáo dục

> **Nhóm chuyên môn:** Y tế, Dược, Mỹ phẩm, TPCN & Giáo dục | **Repository:** `vbc-official/hpe-vocational-certificate-issuance`

## 1. Khi nào kích hoạt
- Trung tâm ngoại ngữ, tin học, cơ sở giáo dục nghề nghiệp (sơ cấp nghề, đào tạo ngắn hạn) thực hiện cấp chứng chỉ, chứng nhận hoàn thành cho học viên.
- Cần chuẩn hóa quy trình đặt in/nhận phôi chứng chỉ, đánh số hiệu, lập Sổ gốc cấp phát và xử lý các trường hợp sai thông tin, cấp lại bản sao.
- Cần lập báo cáo tình hình sử dụng phôi và cấp phát chứng chỉ định kỳ cho cơ quan quản lý nhà nước để tránh sai phạm về văn bằng.

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
- Thông tư 21/2019/TT-BGDĐT ban hành Quy chế quản lý bằng tốt nghiệp THCS, THPT, bằng trung cấp sư phạm, cao đẳng sư phạm, đại học và chứng chỉ của hệ thống giáo dục quốc dân.
- Thông tư 42/2015/TT-BLĐTBXH (và các văn bản sửa đổi) quy định về đào tạo trình độ sơ cấp và mẫu chứng chỉ sơ cấp nghề.
- Quy định về lưu trữ vĩnh viễn Sổ gốc cấp phát văn bằng, chứng chỉ và công khai thông tin cấp văn bằng trên cổng điện tử.

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Loại chứng chỉ/chứng nhận cấp phát** | Chứng chỉ quốc gia (phôi do Bộ/Sở cấp hoặc tự chủ in theo quy định) hay Chứng nhận hoàn thành khóa học nội bộ. |
| **Danh sách học viên đủ điều kiện** | Quyết định công nhận tốt nghiệp/hoàn thành khóa học kèm bảng điểm, ngày sinh, nơi sinh, số CCCD đã đối chiếu. |
| **Thông tin kho lưu trữ phôi** | Tủ khóa an toàn, nhân sự thủ kho/giáo vụ phụ trách phôi và quy trình bàn giao. |
| **Cơ quan chủ quản tiếp nhận báo cáo** | Sở Giáo dục và Đào tạo hoặc Sở Lao động - Thương binh và Xã hội / cơ quan quản lý giáo dục nghề nghiệp địa phương. |

## 4. Quy trình thực hiện từng bước
### Bước 1: Kiểm soát nhập kho, bảo mật phôi chứng chỉ và lập Sổ theo dõi phôi
  - Kiểm đếm từng số seri phôi khi nhận từ cơ quan cấp hoặc nhà in hợp pháp; ghi nhận vào Sổ theo dõi nhập - xuất - tồn phôi và bảo quản trong tủ khóa riêng chống ẩm, chống cháy.
  - Phân biệt rõ Chứng chỉ thuộc hệ thống văn bằng quốc dân (tuân thủ chặt mẫu Bộ/Sở) với Giấy chứng nhận hoàn thành khóa học nội bộ (không dùng tiêu đề gây nhầm lẫn là văn bằng quốc gia).

### Bước 2: Đối chiếu dữ liệu học viên trước khi in (Zero-Error Verification)
  - Yêu cầu học viên kiểm tra và xác nhận lại Họ tên, Ngày tháng năm sinh, Nơi sinh, Giới tính theo đúng CCCD/Giấy khai sinh trước khi đưa vào danh sách in.
  - Ban hành Quyết định công nhận kết quả hoàn thành khóa học có chữ ký của Giám đốc trung tâm làm căn cứ duy nhất để xuất phôi in.

### Bước 3: In ấn, ký đóng dấu và Ghi chép Sổ gốc cấp phát
  - In thông tin lên phôi, gán Số hiệu và Số vào sổ cấp chứng chỉ theo quy tắc đánh số liên tục không trùng lặp.
  - Ghi đầy đủ vào Sổ gốc cấp chứng chỉ (bản giấy đóng dấu giáp lai và bản điện tử sao lưu), trình Giám đốc ký tươi (hoặc ký số theo quy định mới) và đóng dấu đỏ đúng vị trí.

### Bước 4: Xử lý phôi in hỏng, chỉnh sửa sai sót và Cấp bản sao từ sổ gốc
  - Đối với phôi in hỏng/viết sai: tuyệt đối không tự ý vứt bỏ; phải gạch chéo ghi 'HỎNG', lưu giữ nguyên tờ phôi hỏng để lập Biên bản hủy phôi có hội đồng chứng kiến và báo cáo cơ quan quản lý.
  - Khi học viên làm mất chứng chỉ: không cấp lại bản chính; thực hiện cấp Bản sao chứng chỉ từ Sổ gốc (ghi đúng chữ 'BẢN SAO' và thông tin theo sổ gốc).

### Bước 5: Trả chứng chỉ, Công khai tra cứu và Báo cáo định kỳ
  - Khi trả chứng chỉ cho học viên, yêu cầu ký nhận vào Sổ gốc (hoặc Sổ giao nhận) kèm đối chiếu CCCD; nếu nhận thay phải có giấy ủy quyền.
  - Công khai danh sách số hiệu chứng chỉ đã cấp trên website đơn vị (nếu thuộc diện bắt buộc) và nộp Báo cáo tình hình sử dụng phôi, cấp phát chứng chỉ định kỳ cho Sở GD&ĐT.

## 5. Công thức & Quy tắc kiểm soát
- Quy tắc bảo quản Sổ gốc cấp phát văn bằng, chứng chỉ: Lưu trữ VĨNH VIỄN tại đơn vị cấp phát (kể cả khi chuyển địa điểm hay giải thể phải bàn giao cho cơ quan quản lý cấp trên).
- Phương trình cân bằng phôi (Phải khớp 100%): Tổng phôi nhập = Phôi đã cấp hợp lệ + Phôi in hỏng (có biên bản hủy/lưu) + Phôi tồn kho chưa sử dụng.
- Tuyệt đối cấm: Cấp chứng chỉ khi chưa có Quyết định công nhận tốt nghiệp, hoặc tự ý thiết kế 'Chứng chỉ' giống mẫu bằng quốc gia khi chỉ là khóa học kỹ năng ngắn hạn.

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Làm thất lạc phôi chứng chỉ in hỏng mà không lập biên bản hủy, dẫn đến mất cân đối số seri phôi khi thanh tra kiểm tra.
- [!] In sai ngày sinh hoặc tên học viên do không đối chiếu với CCCD trước khi in, sau đó tự ý tẩy xóa sửa trực tiếp trên chứng chỉ.
- [!] Không lưu giữ Sổ gốc cấp chứng chỉ cẩn thận hoặc không sao lưu dữ liệu điện tử dẫn đến không thể tra cứu xác minh cho học viên cũ.

### Checklist đầu ra bắt buộc
- [ ] Quy chế nội bộ về quản lý, bảo mật và cấp phát phôi chứng chỉ, sổ gốc.
- [ ] Mẫu Sổ gốc cấp chứng chỉ và Sổ theo dõi nhập - xuất - tồn phôi theo số seri.
- [ ] Mẫu Biên bản xử lý, hủy bỏ phôi chứng chỉ in hỏng hoặc mất mát.
- [ ] Biểu mẫu Báo cáo định kỳ tình hình sử dụng phôi và cấp phát chứng chỉ nộp cơ quan quản lý giáo dục.
