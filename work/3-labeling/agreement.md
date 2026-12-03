# Độ khớp (Chặng 3)

## Ghi chú về quy trình gắn tay (đọc trước khi xem số khớp)

- **Codex gắn thử trước.** Trước khi nhóm gắn tay, Codex đã gắn 30 tin của phiếu bằng bộ nhãn A. Kết quả nằm ở `work/3-labeling/model-A-30.csv` (đã xoá theo quyết định của nhóm) và ở cột `nhan_codex` trong `hand-labels.csv` cùng phiếu `data/hand_label_sheet.csv` (cột này sau đó đã bị bỏ khỏi tiêu đề phiếu). Chưa lưu prompt và tên model của lượt gắn này.
- **Người 1 gắn tay 30/30**, vào cột `nhan_nguoi_1` của `data/hand_label_sheet.csv`. Lúc người 1 gắn, cột nhãn Codex **nằm ngay cạnh trong phiếu**. Người 1 cũng đã so nhãn của mình với nhãn Codex để tự kiểm.
- **Kết quả: nhãn người 1 trùng nhãn Codex 30/30.** Người 1 cho biết tự gắn. Nhưng vì nhãn Codex hiện sẵn và đã được dùng để đối chiếu, **không khẳng định được nhãn người 1 hoàn toàn độc lập**. Không coi đây là bằng chứng model khớp người.
- **Cách xử lý:**
  - Người 2 gắn trên phiếu sạch `work/3-labeling/phieu_nguoi2.csv`: không có nhãn người 1, không có nhãn Codex.
  - Số "người 1 với người 2" chỉ tính khi có nhãn người 2. Các tin lệch được bàn rồi chốt vào `nhan_chot`, kèm lý do ở `ghi_chu`.
  - Số "model với nhãn chốt" ở Bước 6 sẽ tính bằng một lượt chạy có ghi prompt và tên model trong `prompt.md`, **không dùng lại 30 nhãn Codex ở trên**.
  - Khi đọc số khớp người 1 với người 2, nhớ rằng người 1 có thể bị kéo về phía nhãn model.

| So sánh | Khớp / 30 | % |
|---|---|---|
| Người 1 với người 2 (trước khi chốt) | | |
| Model (prompt v1) với nhãn chốt | | |
| Model (prompt v2) với nhãn chốt | | |

## Bảng nhầm lẫn (prompt v1): hàng là nhãn chốt, cột là nhãn model

| | coc_loc | ngoai_bai | bam_nut | dap_ngan | tu_hoi | hoi_sau | neu_y_rieng |
|---|---|---|---|---|---|---|---|
| coc_loc | | | | | | | |
| ngoai_bai | | | | | | | |
| bam_nut | | | | | | | |
| dap_ngan | | | | | | | |
| tu_hoi | | | | | | | |
| hoi_sau | | | | | | | |
| neu_y_rieng | | | | | | | |

## Ba tin model gắn sai
| Mã tin | Nhãn chốt | Model gắn | Vì sao sai (định nghĩa mơ hồ, thiếu ngữ cảnh, bị câu trong tin lái…) |
|---|---|---|---|
| | | | |

## Phân bố nhãn trên toàn bộ (hoặc mẫu)
