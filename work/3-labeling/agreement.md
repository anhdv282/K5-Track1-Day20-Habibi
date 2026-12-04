# Độ khớp (Chặng 3)

## Ghi chú về quy trình gắn tay

- Để hiểu cách dùng bộ nhãn A, người 1 nhờ Codex gắn thử 30 tin của phiếu làm **ví dụ** (cột `nhan_codex` trong `hand-labels.csv`). Lượt này không lưu prompt và tên model.
- Sau đó **người 1 tự gắn bằng tay** 30/30 tin vào cột `nhan_nguoi_1`.
- Người 2 gắn trên phiếu sạch `phieu_nguoi2.csv`: không có nhãn người 1.
- Người 3 tự gắn độc lập vào cột `nhan_nguoi_3`, sau đó cả 3 người đối chiếu các tin lệch và chốt vào `nhan_chot`.
- Bước 6 dùng một lượt chạy model mới (`Gemini 4 Hydrogen`), có ghi prompt và tên model trong `prompt.md`, không dùng lại 30 nhãn ví dụ.

| So sánh | Khớp / 30 | % |
|---|---|---|
| Người 1 với người 2 (trước khi chốt) | 26 / 30 | 86.7% |
| Người 1 với người 3 (trước khi chốt) | 24 / 30 | 80.0% |
| Người 2 với người 3 (trước khi chốt) | 26 / 30 | 86.7% |
| Cả 3 người khớp nhau (trước khi chốt) | 23 / 30 | 76.7% |
| Model (prompt v1) với nhãn chốt | 27 / 30 (15 đầu: 14/15 · 15 sau: 13/15) | 90.0% (93.3% · 86.7%) |
| Model (prompt v2) với nhãn chốt (trên 15 tin sau) | 15 / 15 | 100.0% |

## Bảng nhầm lẫn (prompt v1): hàng là nhãn chốt, cột là nhãn model

| | coc_loc | ngoai_bai | bam_nut | dap_ngan | tu_hoi | hoi_sau | neu_y_rieng |
|---|---|---|---|---|---|---|---|
| coc_loc | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| ngoai_bai | 0 | 3 | 0 | 0 | 0 | 0 | 0 |
| bam_nut | 0 | 0 | 5 | 0 | 0 | 0 | 0 |
| dap_ngan | 1 | 0 | 0 | 3 | 0 | 0 | 0 |
| tu_hoi | 0 | 1 | 0 | 0 | 8 | 1 | 0 |
| hoi_sau | 0 | 0 | 0 | 0 | 0 | 5 | 0 |
| neu_y_rieng | 0 | 0 | 0 | 0 | 0 | 0 | 2 |

## Ba tin model gắn sai (prompt v1)
| Mã tin | Nhãn chốt | Model gắn | Vì sao sai (định nghĩa mơ hồ, thiếu ngữ cảnh, bị câu trong tin lái…) |
|---|---|---|---|
| `T00288` | `tu_hoi` | `hoi_sau` | Định nghĩa prompt v1 thiếu luật phân xử "hỏi lại gần y câu cũ vẫn là `tu_hoi`"; model thấy từ nối + cùng chủ đề nên xếp nhầm sang `hoi_sau`. |
| `T01301` | `dap_ngan` | `coc_loc` | Thiếu ngữ cảnh `loi_ai_dang_duoc_tra_loi` trong dòng CSV và `kieu = question`; tin chỉ có 2 chữ nên model tưởng là `coc_loc`. |
| `T00421` | `tu_hoi` | `ngoai_bai` | Prompt v1 chưa nêu rõ ví dụ câu hỏi về lớp học (sĩ số, lịch học) vẫn tính là `tu_hoi`, nên model xếp nhầm sang `ngoai_bai`. |

**Kết quả sau sửa prompt 1 vòng (v2):** Sửa dựa trên lỗi ở 15 tin đầu và rà ranh giới luật phân xử, sau đó đo độc lập trên 15 tin sau (`stt` 16–30): độ khớp tăng từ **13/15 (86.7%)** lên **15/15 (100.0%)**, khắc phục được cả `T01301` và `T00421`.

## Phân bố nhãn trên mẫu 300 tin (`labels.csv`)

### Bộ nhãn A (mức chủ động & độ sâu)
| Nhãn A | Số tin | Tỷ lệ |
|---|---:|---:|
| `tu_hoi` | 107 | 35.7% |
| `bam_nut` | 64 | 21.3% |
| `hoi_sau` | 43 | 14.3% |
| `dap_ngan` | 28 | 9.3% |
| `neu_y_rieng` | 23 | 7.7% |
| `ngoai_bai` | 22 | 7.3% |
| `coc_loc` | 13 | 4.3% |
| **Tổng** | **300** | **100.0%** |

### Bộ nhãn B (nhu cầu người học)
| Nhãn B | Số tin | Tỷ lệ |
|---|---:|---:|
| `hieu_khai_niem` | 144 | 48.0% |
| `giai_quyet_bai_tap` | 74 | 24.7% |
| `tuong_tac_xa_giao` | 36 | 12.0% |
| `tom_tat_dinh_huong` | 23 | 7.7% |
| `khac` | 13 | 4.3% |
| `kiem_tra_hieu_bai` | 10 | 3.3% |
| **Tổng** | **300** | **100.0%** |

## Đọc kết quả (Bước 7)
- **Biểu đồ cho phần "Trợ giảng AI" trên dashboard:** Vẽ biểu đồ cột ngang/stacked bar phân bố **Bộ nhãn A** (so tỷ trọng nhóm *Không về bài* 11,7%, *Bị động* 30,7%, và *Chủ động/Đào sâu/Kiến tạo* 57,7%) kèm biểu đồ **Bộ nhãn B** (48,0% hỏi giải thích khái niệm, 24,7% giải quyết bài tập).
- **Quay lại 3 giả thuyết ở Chặng 2:**
  - *H1* (xem hết tuần 0 → quay lại tuần 1) và *H3* (viết Sổ → quay lại tuần sau) đo bằng hành vi video/Sổ, không kiểm trực tiếp qua log chat.
  - *H2* (trả lời bạn học AI → xem hết video nhiều hơn): Đã kiểm định lượng ở Chặng 2 (56,1% so với 38,5%). Kết quả gắn nhãn ở Chặng 3 bổ sung góc nhìn **chất lượng**: trong mẫu 300 tin, nhóm đào sâu + kiến tạo (`hoi_sau` + `neu_y_rieng`) chiếm **22,0%** (66/300 tin), cho thấy có tương tác thực chất giúp suy nghĩ lại bài chứ không chỉ trả lời cho có (`dap_ngan` 9,3%).
- **Quyết định cho thẻ "Dùng trợ giảng AI" trên dashboard:** **Không** tính tin bấm nút (`bam_nut`, chiếm 21,3%) và tin cộc lốc (`coc_loc`, chiếm 4,3%) là "chủ động dùng AI" — giữ nguyên định nghĩa KPI chính **29,8% (175/588 người hoạt động có $\ge 1$ tin tự viết từ 06/10)** như Chặng 2, và ghi chú rõ phương án phụ `34,7%` nếu tính cả `bam_nut`.
