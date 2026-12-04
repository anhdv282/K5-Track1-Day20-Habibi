# Bộ nhãn B · Người học cần gì khi nhắn AI

Cách lấy 50 tin (đã lọc gì, chọn ngẫu nhiên thế nào):
- Lọc bỏ **80 tài khoản** không phải học viên thật theo ngã rẽ N1-B ở Chặng 2 (`nhom_lop` thuộc `dev`, `labcoach-k3`, `(không ghi)` và tài khoản QA `HV0C9965`), giữ lại **2.035 tài khoản** với **1.977 tin nhắn** trong `data/05_tutor_chat.csv`.
- Dùng Python `random.Random(42).sample(chats, 50)` lấy ngẫu nhiên 50 tin để đọc và phân nhóm nhu cầu.

| Nhãn | Định nghĩa (1 câu) | Ví dụ 1 (mã tin) | Ví dụ 2 (mã tin) | Dễ nhầm với nhãn nào, phân biệt thế nào |
|---|---|---|---|---|
| `hieu_khai_niem` | Người học muốn được giải thích thuật ngữ, khái niệm, cơ chế hoặc lý do "vì sao" của kiến thức trong bài. | `T01671` ("judge là gì") | `T01471` ("Vì sao lỗi của agent lại cộng dồn...") | Dễ nhầm với `tom_tat_dinh_huong` (nếu hỏi tổng quan cả bài thì thuộc tóm tắt) và `kiem_tra_hieu_bai` (nếu tự nêu cách hiểu để nhờ xác nhận thì thuộc kiểm tra hiểu bài). |
| `tom_tat_dinh_huong` | Người học muốn xem tổng quan, tóm tắt cả bài giảng hoặc định hướng nội dung trước/trong khi học. | `T00060` ("bài này đang giảng về cái gì vậy") | `T00236` ("tóm tắt nội dung bài học") | Dễ nhầm với `hieu_khai_niem`: phân biệt bằng phạm vi — `tom_tat_dinh_huong` hỏi bao quát cả video/bài, còn `hieu_khai_niem` hỏi một ý cụ thể. |
| `giai_quyet_bai_tap` | Người học cần hỗ trợ làm câu hỏi kiểm tra, bài tập tình huống, công thức hoặc hiểu vì sao chọn sai đáp án. | `T00635` ("Vì sao mình chọn sai câu này?") | `T02064` ("Công thức tính ticket cho cộng phút người...") | Dễ nhầm với `kiem_tra_hieu_bai`: `giai_quyet_bai_tap` gắn với câu quiz/tình huống có đáp án hoặc công thức cụ thể, còn `kiem_tra_hieu_bai` là tự diễn đạt lại lý thuyết. |
| `kiem_tra_hieu_bai` | Người học chủ động nêu cách hiểu, ví dụ, so sánh hoặc nhận định riêng để AI xác nhận đúng-sai và góp ý. | `T01681` ("có thể ví agent card giống như thẻ sinh viên?") | `T00857` ("Mình nghĩ là kết hợp giữa System + Instruction...") | Dễ nhầm với `hieu_khai_niem`: ở `kiem_tra_hieu_bai`, người học đưa ra giả thuyết/ví dụ của mình trước; ở `hieu_khai_niem`, người học hỏi để AI giảng từ đầu. |
| `tuong_tac_xa_giao` | Tin nhắn chào hỏi, trêu đùa, bảo AI làm việc ngoài học tập hoặc gõ ký tự vô nghĩa nên không mang nhu cầu học rõ ràng. | `T00724` ("xin chào") | `T00275` ("jdsabfjbsdaf") | Dễ nhầm với `khac`: `tuong_tac_xa_giao` là tin không có mục đích học/hỗ trợ thực tế, còn `khac` là nhu cầu có chủ đích rõ ràng nhưng ngoài 4 nhóm học tập trên. |
| `khac` | Các nhu cầu có mục đích rõ ràng ngoài 5 nhóm trên như yêu cầu mô phỏng đặc biệt, hỏi thông tin lớp học hoặc kỹ thuật app. | `T00473` ("mô phỏng tình huống peer trả lời sai...") | `T00421` ("có bao nhiêu người trong lớp", từ tập đã lọc) | Dễ nhầm với `tuong_tac_xa_giao`: chỉ xếp vào `khac` khi người học thực sự có yêu cầu cụ thể về lớp học/hệ thống/cách đóng vai, không phải spam hay chào hỏi. |

Nhãn "khác" chiếm bao nhiêu % trong 50 tin: **2% (1/50 tin: `T00473`)**, đạt chuẩn dưới 10%.

## Phân bố trên 50 tin mẫu & gợi ý quyết định sản phẩm
- `hieu_khai_niem`: **21/50 (42%)** → Nhu cầu lớn nhất là giải thích khái niệm/cơ chế ngay lúc xem; nên gắn thẻ chú thích hoặc nút hỏi nhanh theo từng đoạn slide khó.
- `tuong_tac_xa_giao`: **13/50 (26%)** → Tỷ lệ chào hỏi/thử gõ khá cao; nên cải thiện khung chat bằng gợi ý câu hỏi mẫu theo ngữ cảnh video để dẫn người học vào câu hỏi thật.
- `giai_quyet_bai_tap`: **7/50 (14%)** → Tập trung giải thích lỗi sai quiz và tình huống thảo luận với bạn học AI.
- `tom_tat_dinh_huong`: **4/50 (8%)** → Thêm tóm tắt 3 ý chính đầu mỗi video giúp người học nắm khung bài trước khi xem.
- `kiem_tra_hieu_bai`: **4/50 (8%)** → Nhóm người học sâu nhất; có thể gợi ý họ chuyển ý đã kiểm chứng sang Sổ hiểu bài.
- `khac`: **1/50 (2%)**.
