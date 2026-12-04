# Chặng 4 · Phân nhóm, pro user, trả lời sếp

Code: [analysis/chang4.py](analysis/chang4.py) (dùng lại luật Chặng 2 qua `chang2.py`), số in ở [analysis/chang4_output.txt](analysis/chang4_output.txt). Nhãn A cho mọi tin của 4 pro user: [analysis/chang4_pro4_labels.csv](analysis/chang4_pro4_labels.csv). **Kỳ đo: 06/10–30/11/2026. Mẫu số: 588 người hoạt động** (N2-B: có dấu vết từ 06/10, sau lọc 80 tài khoản N1-B), trừ chỗ ghi khác.

## Định nghĩa nhóm

Chia theo hai trục hành vi (số đếm, không cần nhãn): **độ đều đặn** (số ngày có hoạt động học theo luật L12) và **mức chủ động** (tin tự viết cho AI, số lần trả lời bạn học AI, Sổ được nhận xét). **Xem hết video không dùng để chia nhóm**, nên dùng được để so sánh.

| Nhóm | Định nghĩa (tính được) | Số người | % trên người hoạt động |
|---|---|---|---|
| Ghé qua | < 3 ngày có hoạt động học | 456 | 456/588 = 77,6% |
| Học đều | ≥ 3 ngày có hoạt động học, chưa đạt điều kiện chủ động | 81 | 81/588 = 13,8% |
| Học chủ động (pro user) | ≥ 3 ngày có hoạt động học **và** (≥ 5 tin tự viết **hoặc** ≥ 2 lần trả lời lời AI **hoặc** ≥ 1 bản Sổ được nhận xét) | 51 | 51/588 = 8,7% |

Ngưỡng 3 ngày: trung vị số ngày học là 1, và 456/588 người có 0–2 ngày. Ngưỡng 5 tin tự viết: trung vị là 0, chỉ 74/588 người có từ 5 tin trở lên. Trong 51 pro user, 44 người đạt nhờ tin tự viết, 14 người nhờ reply, 12 người nhờ Sổ (một người có thể đạt nhiều điều kiện).

**Đã kiểm nhóm pro user không lẫn tài khoản test, UAT, nội bộ:**
- 80 tài khoản `dev`, `labcoach-k3`, `(không ghi)` và HV0C9965 (QA theo hành vi) đã lọc từ Chặng 2.
- Nhóm lớp của 51 pro user: `AI20K Level 3-4` 49 người, `3A` 1 người, `3B` 1 người. Đều là lớp thật.
- **Nhiều vì bấm nút?** Định nghĩa chỉ đếm tin **tự viết**, không đếm câu tự điền. Có 7/51 pro user có tin bấm nút nhiều hơn tin tự viết, nhưng họ vẫn qua ngưỡng tự viết. Tin tự viết trung vị của nhóm là 10.
- **Để video chạy ở tab khác?** Xem hết tính bằng hợp đoạn đã phát ≥ 90% (Chặng 2), không dùng thời gian mở tab, nên mở tab không làm tăng số.

## So sánh ba tính năng giữa các nhóm

| Nhóm | Video (xem hết = hợp đoạn ≥90%) | Trợ giảng AI (tin tự viết, trả lời lời AI) | Sổ hiểu bài |
|---|---|---|---|
| Ghé qua (456) | Cặp xem hết **312/2.140 = 14,6%** · TB 0,7 video xem hết/người | 97/456 = 21,3% người có tin tự viết · TB 0,9 tin · 15/456 = 3,3% người từng reply | 13 người có bản viết · 12/456 = 2,6% được nhận xét |
| Học đều (81) | Cặp xem hết **1.028/1.644 = 62,5%** · TB 12,7 video xem hết/người | 29/81 = 35,8% người có tin tự viết · TB 0,8 tin · 4/81 = 4,9% từng reply | 0/81 |
| Học chủ động (51) | Cặp xem hết **670/1.121 = 59,8%** · TB 13,1 video xem hết/người | 49/51 = 96,1% có tin tự viết · TB 12,4 tin (thêm 3,8 tin bấm nút) · 21/51 = 41,2% từng reply | 11 người có bản viết · 12/51 = 23,5% được nhận xét |

**Đọc bảng:** cột AI và Sổ là trục dùng để chia nhóm, nên pro user cao hơn ở đó là đương nhiên, không phải phát hiện. Cột Video không dùng để chia: **Học đều và Học chủ động xem hết gần bằng nhau (62,5% so với 59,8%)**. Hỏi AI nhiều không đi kèm xem hết nhiều hơn. Khác biệt lớn nằm giữa "Ghé qua" và hai nhóm còn lại. Dashboard phần C vẽ bảng này.

**Pro user có sâu hơn không? (nhãn, không phải số đếm):** trong mẫu 300 tin đã gắn nhãn ([3-labeling/labels.csv](3-labeling/labels.csv)), tỷ lệ tin `hoi_sau` + `neu_y_rieng` của pro user là **42/145 = 29,0%**, của Học đều là 1/29 = 3,4%, của Ghé qua là 19/88 = 21,6%. Mẫu của Học đều quá nhỏ (29 tin) để kết luận chắc.

## Chân dung 4 pro user (mỗi người đọc 2)

**Cách chọn:** 4 người có nhiều tin tự viết nhất trong nhóm pro user. Cả 4 thuộc `AI20K Level 3-4`. **Cách đọc:** Claude Opus 5.5 đọc toàn bộ 157 tin (05), dấu vết video (04) và Sổ (07, 08), rồi gắn nhãn A cho mọi tin theo bộ A và 11 luật. Luật 10 được dò bằng code: có 2 tin chép nguyên câu gợi ý trên slide, chuyển sang `bam_nut`. Theo đề, đọc log bằng AI được phép ở quy mô này. **Mỗi người trong nhóm cần mở lại 2 người mình soát và kiểm vài mã tin dẫn chứng** (cột "Người đọc").

| Mã | Học lúc nào, bao lâu một lần | Hỏi gì, ở đâu | Nhãn A của các tin (bao nhiêu tin mỗi mức) | Sâu thật hay chỉ nhắn nhiều | Dùng AI để hiểu hay để lấy đáp án | Chấm 5 câu trả lời của AI | Người đọc |
|---|---|---|---|---|---|---|---|
| HV2F457E | 6 ngày học (10/11→28/11), 2 tuần; hay học chiều tối và khuya (14h, 19h, 22h). Mở 17 video, xem hết 4 | Định nghĩa (API, MCP, LLM vs AI), xin file bài giảng, xin tóm tắt; nhiều tin ở 00:00 của video, tức là hỏi trước khi xem | 49 tin: mức 0: 15 (7 `coc_loc`, 8 `ngoai_bai`) · mức 1: 1 · mức 2: 28 `tu_hoi` · mức 3: 3 · mức 4: 2 | **Chỉ nhắn nhiều.** 5/49 = 10,2% tin sâu. Hỏi lặp lại cùng một câu nhiều lần (T01382–T01384), thử hệ thống (T01327, T01381), chào nhiều lần | Để **định hướng và lấy tài liệu**; ít tự nêu ý | **2/5 đúng ý:** T00987 ✓ · T01336 ✓ (không gửi email nhưng tóm tắt ngay) · T00918 ✗ (hỏi một ý, AI giảng sang câu quiz khác) · T01381 ✗ (trả lời mơ hồ, không nói rõ là không cung cấp) · T02133 ✗ (hỏi model gì, AI nói lại về chatbot) | Claude · soát: ___ |
| HV2CCF09 | 4 ngày học (10/11→15/11), 1 tuần, sáng (9–10h) và khuya (22–23h). Mở 24 video, xem hết 21 | Gần như toàn bộ là **trả lời bạn học AI** (Ducky, Naveen) về agent, test, idempotency; chuỗi 3–4 lượt liên tiếp | 38 tin: mức 1: 23 `dap_ngan` · mức 3: 2 · mức 4: 13 · không có mức 0 | **Sâu một phần.** 15/38 = 39,5% sâu. Nhiều câu trả lời ngắn, nhưng khi AI hỏi dồn thì nêu lý do (T01004, T01422, T01441) | Để **hiểu**; tự nêu ý, nhận góp ý "gần đúng / còn thiếu" | **5/5 đúng ý:** T00978 ✓ · T00983 ✓ (gỡ từng ý) · T00994 ✓ (chỉ rõ đúng / thiếu) · T01011 ✓ (sửa hiểu lầm) · T01420 ✓ (người học nói không biết, Snoop trả lời giúp) | Claude · soát: ___ |
| HV949369 | 7 ngày học (08/11→26/11), 4 tuần, **khuya** (22h–0h). Mở 25 video, xem hết 23 | Khái niệm ngày 1 (temperature, attention, giới hạn của model); từ ngày 3 chủ yếu "tóm tắt phần này" (10 tin) | 36 tin: mức 1: 9 (7 `bam_nut`, 2 `dap_ngan`) · mức 2: 19 `tu_hoi` · mức 3: 1 · mức 4: 7 · không có mức 0 | **Sâu ở đầu khoá, sau đó dùng AI làm máy tóm tắt.** 8/36 = 22,2% sâu; tin sâu dồn ở ngày 1 (T00660, T00669, T00676) | Để **hiểu**, rồi để **ôn nhanh** (T00698, T01168, T01907) | **3/5 đúng ý:** T00661 ✓ · T00696 ✓ (hiểu "thuật ngữ" là nói về ý vừa nói) · T01906 ✓ (mở đầu sai "bạn hỏi lại") · T00669 ✗ một phần (đọc nhầm ví dụ tự đặt thành câu quiz) · T00683 ✗ (nói là "ngoài bài giảng", dù câu này là câu gợi ý trên slide) | Claude · soát: ___ |
| HVE1F2C5 | 7 ngày học (09/11→20/11), 2 tuần, trưa và chiều (11–12h, 17h). Mở 21 video, xem hết 15 | Viết lại prompt, few-shot, system prompt, đề lab; phản biện bạn học AI; hỏi lại nhiều khi chưa hiểu | 34 tin: mức 1: 10 (3 `bam_nut`, 7 `dap_ngan`) · mức 2: 7 · mức 3: 10 · mức 4: 7 · không có mức 0 | **Sâu thật.** 17/34 = 50,0% sâu: tự viết lại prompt có lý do (T00846), phản biện AI (T00898, T00899), so sánh (T01730) | Để **hiểu**; xin ví dụ ngoài slide (T00885) | **2/5 đúng ý, 1 một phần:** T00892 ✓ (sửa hiểu lầm về trách nhiệm) · T00894 ✓ (giải thích đề lab) · T00905 ½ (mở đầu như từ chối, rồi hỏi lại chỗ chưa hiểu) · T01141 ✗ (**từ chối nhầm**: nói bài chưa tới, trong khi điều kiện để gọi là agent là nội dung bài) · T01728 ✗ (xin ví dụ 4 lần, T01725–T01728, AI lặp lại nhận xét câu quiz) | Claude · soát: ___ |

**Tổng 4 người:** 45/157 = 28,7% tin ở mức sâu (`hoi_sau` + `neu_y_rieng`), 15/157 = 9,6% ở mức 0 (toàn bộ của HV2F457E). Tin trả lời lời AI sâu **23/49 = 46,9%**, tin tự hỏi sâu 22/108 = 20,4%. AI trả lời đúng điều được hỏi **12/20**. Ba lỗi lặp lại: lạc sang câu quiz, nói nhầm "ngoài bài", và lặp lại câu trả lời cũ khi bị hỏi lại.

## So với số đông

- **Pro user làm điều số đông không làm: trả lời bạn học AI.** 21/51 = 41,2% pro user từng reply, so với 4/81 = 4,9% người Học đều. Trong 4 pro user, độ sâu đến chủ yếu từ các chuỗi trả lời này (46,9% so với 20,4%).
- **Pro user không xem hết nhiều hơn Học đều** (59,8% so với 62,5% cặp). Học đều đã chịu xem bài, chỉ không nói chuyện với AI. Đây là nhóm có thể "dạy" hành vi của pro user qua thiết kế: họ đã có mặt ở cuối video, chỉ thiếu một câu hỏi ngược đúng lúc.
- **Không phải pro user nào cũng sâu.** 1/4 người (HV2F457E) có nhiều tin nhất nhưng sâu ít nhất: tin nhiều là do hỏi lặp, chào và thử hệ thống. Đây đúng là bẫy "mức chủ động chưa phải độ sâu" của đề.

## Insight (mỗi insight có ít nhất 2 mã tin từ 2 người khác nhau)

1. **Độ sâu xuất hiện khi bạn học AI hỏi ngược và người học phải giải thích, không phải khi người học tự hỏi Snoop.** Ở 4 pro user, tin trả lời lời AI sâu 23/49 = 46,9%, tin tự hỏi 22/108 = 20,4%. Dẫn chứng từ 3 người:
   - T01004 (HV2CCF09): bị hỏi dồn nên nêu lý do vì sao hoàn phí quan trọng hơn tra đơn.
   - T00899 (HVE1F2C5): phản biện cách bạn học AI hiểu "nén ngữ cảnh".
   - T00676 (HV949369): giải thích vì sao model trần không biết thời tiết hôm nay.

   Nhưng ở số đông, chỉ 4/81 người Học đều từng reply. Lời hỏi ngược hiện chủ yếu bị bỏ qua: Chặng 2 đo được 98/5.648 = 1,74% lời hỏi ngược được đáp.
2. **Một phần "nhắn nhiều" là ma sát: khi Snoop không trả đúng điều được hỏi, pro user hỏi lại nhiều lần.**
   - T01725–T01728 (HVE1F2C5): xin ví dụ 4 lần, Snoop lặp lại nhận xét câu quiz.
   - T01382–T01384 (HV2F457E): gửi y một câu 3 lần, nhận 3 câu trả lời gần như giống nhau.
   - T01141 (HVE1F2C5) và T00683 (HV949369): Snoop **nói nhầm là ngoài bài** với nội dung có trong bài.

   Đếm số tin để đo "dùng AI" sẽ tính cả ma sát này là engagement.

**Đề xuất cho sản phẩm:** chuyển trọng tâm đầu tư AI từ "trả lời nhiều hơn" sang **"hỏi ngược đúng lúc"**: bạn học AI chỉ hỏi **một câu ở cuối mỗi phần video** mà người học đã xem hết, ưu tiên nhóm Học đều (họ xem hết 62,5% nhưng gần như không reply). A/B với cách hỏi hiện tại. Chỉ số chính là % người trả lời có lý do (nhãn `neu_y_rieng`/`hoi_sau`). Chỉ số canh chừng là % cặp xem hết và M6 (lần dừng trong 10 giây sau lời hỏi ngược). Kèm một sửa nhỏ cho Snoop: khi cùng người hỏi lại gần y câu cũ trong vài phút, đổi cách trả lời (đưa ví dụ khác) thay vì lặp lại.

**Sự kiện còn thiếu:** log không ghi **người học thấy câu trả lời của AI có giúp không**. Không có nút hữu ích/không hữu ích, và không đánh dấu tin hỏi lại vì câu trước chưa đúng ý. Vì vậy không tách được "hỏi lại để đào sâu" với "hỏi lại vì AI trả lời sai", mà phải đọc tay như ở insight 2.

## Trả lời sếp (Bước 3)

**Câu hỏi:** Sản phẩm có đang giúp người học hiểu bài trước buổi lớp không, và tính năng AI có đáng đầu tư tiếp không?

**Kết luận** (Có / Không / Chưa đủ chứng cứ): **Chưa đủ chứng cứ.** Sản phẩm giúp một nhóm nhỏ chuẩn bị bài, nhưng log không đo được "hiểu bài". Hiện AI chỉ đáng đầu tư tiếp ở phần bạn học AI hỏi ngược, chưa đáng đầu tư để trả lời nhiều hơn.

| Con số chứng minh | Định nghĩa | Mẫu số |
|---|---|---|
| **2.010/4.905 = 41,0%** cặp người×video xem hết | Cặp người × video có `video_opened`, hợp các đoạn đã phát ≥ 90% độ dài video (không cộng trùng đoạn xem lại) | 4.905 cặp của 588 người hoạt động, 06/10–30/11 (bỏ 6 video thiếu độ dài) |
| **175/588 = 29,8%** người hoạt động có tự viết cho AI, nhưng chỉ **66/300 = 22,0%** tin ở mức đào sâu hoặc kiến tạo | ≥ 1 tin tự viết trong 05 (không tính câu nút); mức sâu = nhãn A `hoi_sau` hoặc `neu_y_rieng` do model gắn (khớp nhãn tay chốt 27/30 ở prompt v1) | 588 người hoạt động, 06/10–30/11 · mẫu ngẫu nhiên 300 tin của 05 sau lọc 80 tài khoản, cả kỳ |
| **670/1.121 = 59,8%** (pro user) so với **1.028/1.644 = 62,5%** (Học đều) cặp xem hết | Như dòng 1, tách theo nhóm Chặng 4; xem hết **không** dùng để chia nhóm | 51 pro user và 81 người Học đều, 06/10–30/11 |

Đọc: chưa tới một nửa số video được mở là xem hết. Dùng AI nhiều không đi kèm xem hết nhiều hơn. Cái AI tạo ra được là độ sâu khi người học bị hỏi ngược (46,9% tin trả lời của 4 pro user là sâu), nhưng rất ít người trả lời.

**Một đề xuất cho đội sản phẩm:** A/B "một câu hỏi ngược ở cuối mỗi phần đã xem hết" cho nhóm Học đều. Đo % người trả lời có lý do; canh chừng bằng % xem hết và lần dừng video. Kết quả quyết định có đầu tư tiếp vào AI hay không.

**Một điều tracking còn thiếu:** không có **kết quả hiểu bài ở buổi lớp** gắn với `ma_hv` (ví dụ điểm câu hỏi đầu buổi, hay giảng viên đánh dấu). Thiếu cái này thì mọi số chỉ đo "chuẩn bị" (xem, hỏi, viết), không đo được "hiểu".
