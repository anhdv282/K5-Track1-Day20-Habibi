# Độ khớp (Chặng 3)

## Ghi chú về quy trình gắn tay

- Để hiểu cách dùng bộ nhãn A, người 1 nhờ Codex gắn thử 30 tin của phiếu làm **ví dụ** (cột `nhan_codex` trong `hand-labels.csv`). Lượt này không lưu prompt và tên model.
- Sau đó **người 1 tự gắn bằng tay** 30/30 tin vào cột `nhan_nguoi_1`.
- Người 2 gắn trên phiếu sạch `phieu_nguoi2.csv`: không có nhãn người 1.
- Bước 6 dùng một lượt chạy model mới, có ghi prompt và tên model trong `prompt.md`, không dùng lại 30 nhãn ví dụ.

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
