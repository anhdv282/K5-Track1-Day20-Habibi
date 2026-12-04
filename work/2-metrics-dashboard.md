# Chặng 2 · Đo và dựng dashboard

> **Trạng thái: nhóm đã chốt 5 ngã rẽ** (N1-B, N2-B, N3-B, N4-B, N5-B, xem bảng ngã rẽ). Mọi số dưới đây tính theo các lựa chọn đó và khớp với [analysis/chang2_output.txt](analysis/chang2_output.txt). Đã bổ sung lượt đọc dấu vết và đối chiếu hai câu hỏi bằng Codex.
>
> Code: [analysis/chang2.py](analysis/chang2.py) (in mọi số ra [analysis/chang2_output.txt](analysis/chang2_output.txt)), dashboard: [analysis/chang2_dashboard.py](analysis/chang2_dashboard.py). Chạy: `python work/analysis/chang2.py` từ gốc repo, cần pandas và matplotlib.
>
> Quy ước: mọi tỷ lệ ghi `tử/mẫu`. Khoảng thời gian mặc định **06/10–30/11/2026** (từ ngày 04 bắt đầu ghi). Tuần T2–CN; tuần 30/11 chỉ có 1 ngày nên không dùng làm kỳ đo. "Người hoạt động" = 588 người (N1-B, N2-B). **"% dùng trợ giảng AI" có một định nghĩa chính:** người có ≥1 tin **tự viết** trong `05` (bỏ 2 mẫu câu tự điền khi bấm nút) **từ 06/10** = **175/588 = 29,8%**. Phương án tính cả tin bấm nút: 204/588 = 34,7%.

## Gốc của bộ metric: đi từ dưới lên (theo slide 25–27)

Theo slide 25–27, đi từ use case lên metric. Không chọn DAU vì app khác dùng, không chọn MAU vì số to.

| Use case | Natural cadence (nhịp tự nhiên) | Core action | Active user | Metric thật sự |
|---|---|---|---|---|
| Học trước một buổi lớp để vào lớp hiểu được ý chính (Chặng 1, core job) | **Tuần**, học dồn theo đợt bài. 613/882 = 69,5% người-tuần có phiên chỉ vào app 1 ngày (Chặng 1, `02`). Nội dung AI20K mở theo `ngay_hoc`, trung vị 4 ngày sau ngày đầu tiên bài có người mở trong log (mốc quan sát; bản xuất không có lịch buổi lớp) | Học xong nội dung một bài: xem ≥90% một video (hợp đoạn) **hoặc** có bản viết Sổ (`che_do = viet`) được Snoop nhận xét | Người **trong tuần** có ≥1 core action | **Weekly Prepared Learners (WPL)**: số người học đã chuẩn bị trong tuần |

So với Chặng 1: bản đầu của Core Action Card đặt "xong" = xem ≥80% **và** có tương tác AI, **hoặc** sổ reviewed. **Nhóm đã chốt bỏ điều kiện AI** (theo slide 25–27, không cộng thêm hành động để metric trông đẹp; người xem hết mà không cần hỏi AI vẫn đã chuẩn bị) và **nâng ngưỡng lên 90%** theo N3. Đã sửa Core Action Card ở [1-product.md](1-product.md) cho khớp. Trợ giảng AI vẫn giữ metric riêng ở cấp tính năng (M7 và % dùng AI).

## Cây metric (theo slide 6–10)

```
                         NORTH STAR · Weekly Prepared Learners (M1)
                 người có ≥1 video xem ≥90% (hợp đoạn) HOẶC ≥1 ý Sổ được nhận xét / tuần
                                              │
     ┌──────────────────────────┬─────────────┴──────────────┬───────────────────────────┐
  Retention (M4)          Activation D7 (M2)                Chỉ báo sớm Day 0 (M5)
  độ rộng: tuần sau       lần đầu xem hết 1 video           ngày đầu đã xem ≥50% một video
  còn quay lại học?       trong 7 ngày
     │
     ├── VIDEO ────────────── M3 Engagement: số video xem hết / người-tuần · % cặp xem hết ≥90%
     │                        canh chừng M6: % lần dừng trong 10 giây sau lời hỏi ngược
     ├── TRỢ GIẢNG AI ─────── M7 tỷ lệ đáp lại hỏi ngược (reply / lời Ducky, Naveen hiện ra)
     │                        phụ: % người dùng AI (tự viết) · canh chừng phụ: % tin hỏi lại cùng câu
     └── SỔ HIỂU BÀI ──────── M8 % người hoạt động từ 17/11 viết ≥1 ý · viết lại sau nhận xét
```

**Kiểm North Star bằng checklist slide 10:**

| Tiêu chí (slide 10) | WPL có đạt không |
|---|---|
| Thể hiện giá trị | Đạt một phần. Đếm người **đã học xong nội dung** chứ không đếm lượt mở. Đây vẫn là proxy, vì "hiểu" chỉ có ở Sổ |
| Phản ánh chiến lược | Đạt. Sản phẩm bán "chuẩn bị trước buổi lớp" |
| Leading indicator | Đạt. Nhích trước kết quả học trên lớp (data chưa có) và trước retention |
| Không phải vanity | Đạt. Không tăng khi chỉ mở app, để tab chạy hay bấm nút tự điền |
| Hành động được | Đạt. Đội video, AI, Sổ đều có input metric riêng bên dưới |
| Dễ hiểu | Đạt. "Tuần này bao nhiêu người đã chuẩn bị bài" |
| Đo được | Đạt. `04.cac_doan_da_xem` + `03.do_dai_giay` + `08.so_hieu_bai_reviewed` (`che_do = viet`) |

**Bad NSM vs Actual NSM (slide 9):**

| Bad NSM | Vì sao xấu | Actual NSM |
|---|---|---|
| Số tin nhắn với AI | Output. Tăng khi AI trả lời kém (26,9% tin có số lần hỏi lại ≥1 là hỏi lại cùng câu, 59/219, `05.lan_hoi_thu_ve_cung_cau`) hoặc khi bấm nút tự điền (29,0% tin là câu tự điền, 454/1.564) | WPL |
| Số lượt mở video | Output. 40,6% cặp người×video có `video_opened` nhưng **log không ghi đoạn phát nào** (1.993/4.905). Mỗi cặp mở trung bình 1,94 lần, tối đa 44 lần | WPL |
| DAU / số phiên | Sai nhịp (học theo tuần). 48,6% người-ngày có dấu vết mà không có hoạt động học nào (990/2.039, luật N5-B) | WPL theo tuần |

## Bộ metric (Bước 1)

Xếp nấc theo **Measurement Ladder** (slide 10, 12, 34): Visitor → Activation → Core Action → Retention. Bỏ Revenue vì không có data.

| # | Metric | Định nghĩa | File và cột | Output / outcome | Nấc · thấy sau | Số | Vì sao chọn · chỉ số canh chừng |
|---|---|---|---|---|---|---|---|
| M1 | **North Star · WPL** | Số người có ≥1 cặp người×video đạt hợp đoạn ≥90% (thời điểm đạt rơi vào tuần đó) **hoặc** ≥1 `so_hieu_bai_reviewed` có `che_do = viet` (bản viết được nhận xét, khớp Core Action Card Sổ ở Chặng 1) trong tuần | `04.cac_doan_da_xem`, `03.do_dai_giay`, `08.su_kien`, `08.che_do` | **Outcome (proxy)** | Core Action · tuần | Tuần 23/11: **60** (60/137 = 43,8% người có hoạt động học trong tuần). Tuần 16/11: 94/141 = 66,7%. Tuần 09/11: 118/265 = 44,5% | Theo slide 10. Canh chừng: M6 |
| M2 | Activation D7 | **Bắt đầu** = dấu vết đầu tiên ở bất kỳ file (không dùng ngày tạo tài khoản). **Activation** = lần đầu một video đạt hợp đoạn ≥90%. **Khung** = 7 ngày | 01–08 để tìm dấu vết đầu; `04` | Output gần outcome | Activation · D7 | **158/507 = 31,2%** (người mới có dấu vết đầu 06/10–23/11) | KPI riêng, một lần duy nhất với mỗi người. **Không** dùng D7 để kiểm H1: khung 7 ngày tràn sang tuần 1, nên lượt xem hết ở tuần 1 vừa là activation vừa là "quay lại". H1 kiểm bằng activation trong tuần 0 (xem Ba giả thuyết) |
| M3 | Engagement (độ sâu) | Số video xem hết (≥90%) trên mỗi người-tuần có hoạt động học | `04` | Output | Core Action · tuần | TB **3,1**, trung vị 0 (645 người-tuần có hoạt động học, tới tuần 23/11). 290/645 = 45,0% người-tuần có ≥1 video xem hết. Độ rộng: 202/645 = 31,3% có hoạt động học ở ≥2 tính năng | Theo slide 17–19, engagement là độ sâu. Canh chừng: M6 |
| M4 | **Retention tuần** | 6 thành phần ở dưới | 02/04/05/06/07/08 | Outcome hành vi | Retention · tuần 1, tuần 2+ | **W1 155/504 = 30,8%** · W2 84/481 = 17,5% · W3 21/129 = 16,3% | Theo slide 17–19, đây là độ rộng. Nhịp tuần lấy từ Chặng 1 |
| M5 | **Chỉ báo sớm** · Day 0 | % người mới đã xem ≥50% (hợp đoạn) một video **ngay trong ngày đầu tiên** | `04` | Output | Visitor→Activation · **Day 0** | **103/560 = 18,4%**. W1 của nhóm có: 41/95 = 43,2%; nhóm không: 114/409 = 27,9% | Theo slide 34, cần bắt được người chưa thấy giá trị từ ngày 0, trước khi họ âm thầm rời bỏ |
| M6 | **Canh chừng** · lần dừng trong 10 giây sau lời hỏi ngược | % lần `pause` (flush `ly_do_ghi = pause` có đoạn mới) xảy ra **trong 10 giây sau** một lời Ducky/Naveen của cùng người (ghép theo `thoi_diem_vn`) | `04.ly_do_ghi`, `06.agent`, `06.thoi_diem_vn` | Output (rủi ro) | Core Action · tuần | **Cửa sổ 10 giây: 565/6.576 = 8,6%**, mốc giả (dời lời AI +5 phút) 237/6.576 = 3,6% → vượt 5,0 điểm %. Cửa sổ 5 giây: 2,8% vs 2,0% (vượt 0,8). Cửa sổ 30 giây: 24,8% vs 9,8% (vượt 14,9). Xem ghi chú dưới bảng | Theo slide 7 (LinkedIn): đẩy tương tác với bạn học AI lên có thể làm video bị dừng nhiều hơn. Chặng 1 đã thấy video tự dừng khi AI hỏi ngược. Đây là **trùng thời điểm**, log không ghi lần dừng nào là do AI |
| M7 | Trợ giảng AI · tỷ lệ đáp lại hỏi ngược | (người, `loi_ai_ma` của Ducky/Naveen) có tin `05.kieu = reply` nối đúng `dang_tra_loi_loi_ai_ma` | `06.loi_ai_ma`, `05.dang_tra_loi_loi_ai_ma` | Output | Core Action · tuần | **98/5.648 = 1,74%**. 36/330 người từng thấy lời hỏi ngược đã reply ≥1 lần | Chặng 1 lấy reply làm core action của tính năng AI. Phụ: % dùng AI (định nghĩa chính) 175/588 = 29,8%. Canh chừng phụ: % tin hỏi lại cùng câu 26,9% |
| M8 | Sổ hiểu bài · viết ≥1 ý | Người có dòng `07` hoặc `so_hieu_bai_reviewed`, cùng điều kiện `che_do = viet` / người hoạt động từ 17/11 | `07`, `08` | **Outcome (proxy)**: người học tự diễn đạt | Core Action · tuần | **25/313 = 8,0%**. Mở tab 112/313 = 35,8%. Viết lại sau nhận xét 16/313 = 5,1% | Gần "hiểu bài" nhất (Chặng 1). Canh chừng: tỷ lệ viết/mở 25/112 = 22,3% |

**Ghi chú M6 · cửa sổ 10 giây:** chọn **10 giây** vì Chặng 1 thấy video tự dừng gần như ngay khi bạn học AI hỏi ngược, cộng vài giây trễ giữa lúc dừng và lúc trình phát gửi flush. Số **phụ thuộc mạnh vào cửa sổ**: 5 giây gần như không vượt mốc giả (có thể vì flush ghi trễ hơn 5 giây, hoặc đồng hồ giữa 04 và 06 lệch), còn 30 giây vượt 14,9 điểm % nhưng gom cả những lần dừng do người học đọc lời AI rồi tự dừng. Vì vậy dùng M6 để **so theo thời gian và giữa hai nhánh A/B** với cùng cửa sổ 10 giây, không đọc 8,6% như số tuyệt đối. Không ghép được theo vị trí giây vì `06.vi_tri_trong_video_giay` trống ở 99,0% dòng (xem mục tracking còn thiếu).

**Activation:** bắt đầu = dấu vết đầu tiên ở bất kỳ file, chỉ tính người có dấu vết đầu từ 06/10 · activation = lần đầu một video đạt hợp đoạn ≥90% · khung = 7 ngày.

**Retention (6 thành phần):**
1. **Ai:** người học sau lọc N1-B có dấu vết đầu tiên từ 06/10. Bỏ 111 người bắt đầu trước 06/10, vì lúc đó 04 chưa ghi nên không biết họ "mới" hay không.
2. **Mốc bắt đầu:** tuần (T2–CN) của dấu vết đầu tiên, **không** dùng ngày tạo tài khoản. Ví dụ: trong số người có tài khoản tạo ngày 05/11, chỉ 31 người có dấu vết đầu ngay ngày 05/11; 153 người bắt đầu ngày 09/11, 96 người ngày 10/11.
3. **Hành vi tính là quay lại:** có ít nhất một dòng **hoạt động học** trong tuần, theo luật L12 viết ở ngã rẽ N5 (đoạn video mới, tin tự viết, bản viết hoặc nhận xét trong Sổ). Không tính phiên, mở màn hình, flush rỗng, tin bấm nút hay lời AI tự hiện.
4. **Nhịp:** tuần (Chặng 1).
5. **Kỳ đo:** tuần 1, 2, 3 sau tuần đầu. Chỉ tính ô đã quan sát đủ, tức là tới tuần 23–29/11.
6. **Mẫu số:** cỡ cohort, chỉ gồm các cohort đã đủ thời gian quan sát kỳ đó (W1: 504 người, W2: 481, W3: 129).

**North Star:** WPL (M1) · **Chỉ báo sớm:** Day 0 ≥50% (M5) · **Chỉ số canh chừng:** % lần dừng trong 10 giây sau lời hỏi ngược (M6).

**Retention và Engagement là hai trục khác nhau (theo slide 17–19).** Retention (M4) đo **độ rộng**: còn bao nhiêu người quay lại theo nhịp tuần. Engagement (M3) đo **độ sâu**: mỗi tuần họ học sâu tới đâu. Ma trận 2×2 (slide 18) để sẵn cho Chặng 4: trục ngang là số tuần có hoạt động học, trục dọc là số video xem hết / tuần.

**Hook model (theo slide 37–44):**

| Bước Hook | Tính năng | Metric đo bước đó | Số |
|---|---|---|---|
| Trigger (external) | Bạn học AI hỏi ngược, câu hỏi bật lên | Số lời hỏi ngược hiện ra | 5.648 cặp (người, lời) |
| Action | Hỏi Snoop, trả lời bạn học AI | M7 tỷ lệ reply · % dùng AI (tự viết, từ 06/10) | 1,74% · 29,8% (175/588) |
| Variable reward | Câu trả lời và nhận xét của Snoop | Chưa đo được: không có nút đánh giá trong data (Chặng 1) | — |
| Investment | Viết Sổ, số ý đã viết, viết lại | M8 · viết lại sau nhận xét | 8,0% · 5,1% |

Theo slide 44, gamification chỉ tốt khi phục vụ core loop. Bạn học AI là trigger, nhưng 98,3% lời hỏi ngược không được đáp lại, và lời hỏi ngược còn đi kèm thêm khoảng 5 điểm % lần dừng video (M6). Bộ đếm chuỗi ngày (🔥, chưa có trong data) đếm **ngày**, ngược với nhịp tuần. Nó có thể thưởng cho việc mở app, không thưởng cho việc học xong bài → nên đổi thành chuỗi **tuần đã chuẩn bị**.

## Ba giả thuyết
1. **H1:** Người học **xem hết ≥1 video (hợp đoạn ≥90%) ngay trong tuần đầu (tuần 0 của cohort)** thì **có hoạt động học ở tuần 1** nhiều hơn, vì họ đã thấy giá trị ngay từ đầu (activation → retention). Kiểm bằng tuần 0 chứ không bằng Activation D7, để biến "nguyên nhân" xảy ra trước kỳ đo "quay lại".
2. **H2:** Người học **trả lời bạn học AI** thì **xem hết video** nhiều hơn, vì câu hỏi ngược buộc họ chú ý và tự nghĩ (trigger → action trong Hook).
3. **H3:** Người học **viết Sổ hiểu bài và được nhận xét** thì **quay lại tuần sau** nhiều hơn, vì đó là investment (Hook, slide 42–43).

## Lọc tài khoản (Bước 2)

2.115 tài khoản, **686 có ≥1 dấu vết** ở 02/04/05/06/07/08 (32,4%). Nhóm 2A: 0/148 · 2B: 1/148 (chỉ 9 dòng trong 02) · labcoach-k3: 0/21 · AI20K Level 2: 17/362 · AI20K Level 3-4: 487/721 · 3A: 108/329 · 3B: 61/328 · dev: 3/5 · (không ghi): 9/53.

| Lọc | Dựa vào | Số tài khoản | Nhóm chốt |
|---|---|---|---|
| `dev` | `01.nhom_lop`. Màn đã mở (02): assessment 18, progress 14, sandbox 12 lượt; có tài khoản chat kiểu thử hệ thống | 5 (3 có dấu vết) | Bỏ |
| `labcoach-k3` | `01.nhom_lop`, người hỗ trợ | 21 (**0 dấu vết**) | Bỏ (không đổi số nào) |
| `(không ghi)` | Không thuộc lớp nào. 47 tài khoản tạo cùng 15/09, 6 tài khoản tạo lẻ (12/09, 2 tài khoản 13/10, 17/11, 26/11, 29/11). 9 có dấu vết. Hai tài khoản tạo 13/10 (HV5C2EE7, HV730E6C) dùng 13–14/10, chat kiểu dò hệ thống (hỏi slide do ai làm, "hi" lặp lại); HV28D59A vào màn sandbox | 53 (9 có dấu vết) | **Bỏ (N1-B)** |
| Hành vi giống QA/UAT | **Luật L1b:** có ≥1 ngày với ≥500 dấu vết video **và** ≥200 lần tua (p99 của một người-ngày = 40), **và** ≥90% tin chat (≥20 tin) là câu tự điền | 1: **HV0C9965** (AI20K Level 3-4). 23/11: 1.226 dấu vết, 285 lần tua. 24/11: 971 dấu vết, 242 lần tua. 72/72 tin là câu tự điền, rơi đúng 2 ngày đó. Người-ngày tua nhiều thứ ba chỉ 151 | **Bỏ** |
| Không lọc (xem rồi giữ) | HV88FD8F, HV739156: ≥90% tin tự điền nhưng video bình thường (231, 348 dòng). HV54D5F1, HVD943A5, HVFA5331: tua nhiều nhưng học rải 11–14 ngày. Tin có chữ "prompt injection" / "system prompt" (ví dụ T00027, T00444, T01977): phần lớn là người học đang **thực hành bài về bảo mật prompt**, nên không dùng làm tiêu chí lọc | — | Giữ |

**Các số chính đổi bao nhiêu** (N2-B, xem hết = hợp đoạn ≥90%):

| Phương án | Người hoạt động | % cặp xem hết | % người có ≥1 video xem hết | % dùng AI (tự viết, chat từ 06/10) |
|---|---|---|---|---|
| N1-A: bỏ dev + labcoach-k3 (26 TK) | 596 | 2.033/4.951 = 41,1% | 197/596 = 33,1% | 178/596 = 29,9% |
| + bỏ (không ghi) | 589 | 2.032/4.931 = 41,2% | 196/589 = 33,3% | 175/589 = 29,7% |
| + bỏ QA-like | 595 | 2.011/4.925 = 40,8% | 196/595 = 32,9% | 178/595 = 29,9% |
| **N1-B: cả hai (80 TK)** | **588** | **2.010/4.905 = 41,0%** | **195/588 = 33,2%** | **175/588 = 29,8%** |

→ Tỷ lệ gần như không đổi (lệch dưới 0,4 điểm %). Lọc chủ yếu để **làm sạch tử số tuyệt đối và các ca cực trị**: HV0C9965 một mình có 2.221 dòng video, nhiều nhất trong data, và 72 tin chat.

## Năm ngã rẽ (Bước 3)

**Nhóm đã chốt cả 5 ngã rẽ theo phương án B.** Số của phương án A giữ lại để thấy lựa chọn đổi số bao nhiêu. Với mỗi ngã rẽ, các số khác lấy theo lựa chọn đã chốt ở những ngã rẽ còn lại.

| # | Ngã rẽ | Phương án A | Số A | Phương án B | Số B | **Nhóm chốt** và lý do (theo slide) |
|---|---|---|---|---|---|---|
| N1 | Lọc tài khoản | Chỉ theo tên nhóm: dev, labcoach-k3 (26 TK) | 596 người hoạt động · 2.033/4.951 = 41,1% cặp xem hết · 178/596 = 29,9% dùng AI | Thêm (không ghi) + QA theo hành vi (80 TK) | 588 · 2.010/4.905 = 41,0% · 175/588 = 29,8% | **B.** Tỷ lệ gần như không đổi, nhưng (không ghi) không gắn với lớp nào, nên không đưa được vào cohort hay lịch học. HV0C9965 làm méo số tuyệt đối và các phân phối (tua, chat). Chi phí của B: mất 9 người có thể là học viên thật. |
| N2 | Ai là người hoạt động, khoảng nào | Có dấu vết ở bất kỳ file, toàn bộ data (16/09→30/11); chat cũng tính toàn kỳ | **673** người. % dùng AI 261/673 = **38,8%** (cả bấm nút: 290/673 = 43,1%) | Có dấu vết từ **06/10**; chat cũng tính từ 06/10 | **588**. % dùng AI 175/588 = **29,8%** (cả bấm nút: 204/588 = 34,7%). Biến thể B2, bắt buộc có `session_started`: 572 người, 172/572 = 30,1% | **B.** 85 người chỉ hoạt động trước 06/10, toàn là 05 (306 tin) và 02, vì lúc đó 04 chưa ghi. Theo A, họ vào mẫu số mà không thể "xem hết". Tính AI theo A thì được lợi vì chat ghi sớm nhất. Không chọn B2: 16 người không có phiên nào trong 02 vẫn có 350 dòng video. Chỉ 3/204 người có chat mà không có phiên. |
| N3 | Xem hết (đơn vị + luật) | Đơn vị **cặp người×video**, luật `video_ended` | **1.954/4.905 = 39,8%** | Cặp, **hợp đoạn ≥90%** | **2.010/4.905 = 41,0%** (≥80%: 42,3% · ≥95%: 39,4%) | **B, cặp, 90%.** Theo slide 25–27, core action là học xong nội dung, không phải chạm giây cuối. Ma trận: **96 cặp có `ended` nhưng chưa tới 90%**, và **152 cặp tới ≥90% mà không có `ended`**. 60 cặp có `ended` mà hợp đoạn dưới 50% (14 cặp có tua vào 5% cuối). Đơn vị **mỗi lượt mở** cho 2.124/9.540 = 22,3%, vì 59,9% lượt mở không có đoạn phát nào được ghi trong log và một cặp mở tới 44 lần: con số đó đo thao tác chứ không đo việc học xong. Bẫy cộng thẳng: 926/4.905 = 18,9% cặp vượt 100% (31,8% nếu chỉ tính cặp có đoạn). 6 video thiếu độ dài: xem ghi chú L6b dưới bảng. |
| N4 | Ai dùng Sổ, mẫu số | **Mở tab** (`so_hieu_bai_opened`) | Kỳ đo của tử số: toàn bộ data `08` (sự kiện Sổ chỉ có từ 17/11). /tài khoản sau lọc 112/2.035 = 5,5% · /người hoạt động 06/10–30/11 112/588 = 19,0% · **/người hoạt động 17/11–30/11 112/313 = 35,8%** | **Viết ≥1 ý** (`07` hoặc `so_hieu_bai_reviewed`, `che_do = viet`) | Cùng kỳ. /tài khoản sau lọc 25/2.035 = 1,2% · /người hoạt động 06/10–30/11 25/588 = 4,3% · **/người hoạt động 17/11–30/11 25/313 = 8,0%** | **B, chia cho người hoạt động từ 17/11.** Mở tab là output. Viết là investment (Hook), gần "tự diễn đạt" nhất (Chặng 1). Mẫu số phải là người **có thể** thấy tính năng: chia cho người hoạt động cả kỳ thì phạt Sổ vì những tuần nó chưa ra mắt. Chia cho tài khoản thì mẫu số gồm cả tài khoản không có dấu vết: sau lọc, **1.362/2.035** tài khoản không có dấu vết nào trong toàn kỳ 16/09–30/11, và **1.447/2.035** không có dấu vết nào trong 06/10–30/11. |
| N5 | Thế nào là quay lại | Có **`session_started`** trong tuần (đếm phiên) | W1 140/504 = **27,8%** · W2 95/481 = 19,8% · W3 20/129 = 15,5%. Phiên/tuần TB 2,15 (max 24) so với ngày/tuần 1,47; 110/872 = 12,6% người-tuần có ≥2 phiên mà chỉ 1 ngày | Có **hoạt động học** trong tuần (luật L12 bên dưới, đếm tuần) | W1 155/504 = **30,8%** · W2 84/481 = 17,5% · W3 21/129 = 16,3% | **B.** Theo slide 21–24 (nature vs nurture): quay lại phải là quay lại **vì nhu cầu học**. Lời AI tự hiện, câu hỏi bật lên, thông báo là nurture, chúng không chứng minh người học cần. 62,0% dòng flush có `ly_do_ghi = hidden` (18.197/29.373), và 84,9% trong số đó rỗng. 48,6% người-ngày có dấu vết mà không có hoạt động học (990/2.039). Đếm phiên thì thổi phồng tần suất; đếm "dấu vết bất kỳ" cho W1 = 43,7% (220/504), cao giả. Đếm **tuần** chứ không đếm phiên hay ngày vì nhịp là tuần (Chặng 1). |

**Luật L12 (N5-B) · "hoạt động học" là gì, viết bằng chữ.** Một người có hoạt động học trong tuần nếu trong tuần đó có **ít nhất một** dòng sau:

| Được tính | File · sự kiện | Số dòng (người hoạt động, từ 06/10) |
|---|---|---|
| Phát được đoạn video mới | `04` `video_segments_flushed` có `cac_doan_da_xem` **khác rỗng** | 11.602 / 27.009 dòng flush |
| Tự viết tin cho AI (hỏi Snoop, trả lời bạn học AI, nhắc tên AI) | `05` mọi `kieu` (question, reply, mention), **trừ** 2 mẫu câu tự điền khi bấm nút | 1.110 |
| Viết một ý trong Sổ | `07` một dòng bản viết (theo `tao_luc_vn`) | 101 |
| Viết xong và được Snoop nhận xét, hoặc trả lời ôn tập và được nhận xét | `08` `so_hieu_bai_reviewed` (mọi `che_do`: đều là người học tự viết câu trả lời) | 164 |

| **Không** tính | Vì sao |
|---|---|
| `02` `session_started`, `logged_in`, `logged_out`, `view_opened` | Mở app, chuyển màn: thao tác, chưa học |
| `04` `video_opened`, `video_seeked`, `video_ended`, và flush **rỗng** | Mở có thể do tự khôi phục; tua và ended không chứng minh đã xem (N3); 84,9% flush `hidden` là rỗng |
| `05` tin tự điền (bấm nút "giải thích đoạn này", "vì sao mình chọn sai") | 454 tin. Một cú bấm, người học không tự viết gì |
| `06` mọi lời của bạn học AI | AI tự hiện ra, không phải hành động của người học (nurture) |
| `08` `so_hieu_bai_opened`, `closed`, `nghe_lai`, `on_tap_shown`, `on_tap_clicked`, `bang_the_*` | Mở, đóng, bấm. Nếu "nghe lại" có phát video thì đã được đếm qua flush của `04` |

So với bản nháp: bản nháp tính **mọi** tin `05` (cả tin bấm nút) và **mọi** sự kiện `08` (cả mở tab), trái với chữ "hoạt động học". Sửa theo L12 làm W1 đổi từ 156/504 = 31,0% thành **155/504 = 30,8%**, W2 từ 90/481 = 18,7% thành **84/481 = 17,5%**. Danh sách số đổi theo ở cuối file.

**Ghi chú L6b · 6 video không có `do_dai_giay`** (`d02-v02-double-diamond`, `d02-v03-automate-or-augment`, `d07-v04` tới `d07-v07`). **31 cặp** của **14 người** bị ảnh hưởng; không cặp nào có `video_ended`. Cách xử lý đã chọn: **loại khỏi mẫu số % xem hết**, không đoán độ dài (không có độ dài thì không tính được hợp đoạn / độ dài). Số đổi bao nhiêu:

| Cách xử lý | % cặp xem hết |
|---|---|
| **(1) Loại khỏi mẫu số (chọn)** | **2.010/4.905 = 41,0%** |
| (2) Giữ trong mẫu số, coi là chưa xem hết | 2.010/4.936 = 40,7% |
| (3) Giữ, dùng `video_ended` cho riêng 31 cặp đó | 2.010/4.936 = 40,7% (không cặp nào có ended) |

Lệch 0,3 điểm %, không đổi kết luận. Các cặp này vẫn được tính vào "người hoạt động" và retention (họ có đoạn video mới), chỉ không vào tử số và mẫu số của "xem hết".

## Kiểm tay 10 cặp người × video (Bước 4)

Bảng và toàn bộ dòng 04 của 10 cặp (`random_state = 20`): [analysis/kiem_tay_10cap.md](analysis/kiem_tay_10cap.md). Codex đọc trực tiếp các dòng sự kiện, ghi hợp đoạn và so với ngưỡng 90% để điền cột "Kết luận tay".

| # | ma_hv × video | Luật A (ended) | Luật B (hợp đoạn) | Kết luận tay | Khớp A | Khớp B |
|---|---|---|---|---|---|---|
| 1 | HVA01FA2 × d02-r2-v04 | có | 100,0% → xem hết | Xem hết. Các đoạn nối từ 0 đến 185,5 giây, phủ trọn video. Đoạn 0–4,4 và 131–140,8 đã nằm trong phần được phủ. | Khớp | Khớp |
| 2 | HV4056A5 × d03-r2-v02 | không | 0,0% → chưa | Chưa xem hết. Chỉ có lần mở. Log ghi 0/182,4 giây dưới dạng đoạn đã phát. | Khớp | Khớp |
| 3 | HV470EA3 × d02-r2-v01 | không | 54,8% → chưa | Chưa xem hết. Các đoạn nối từ 0 đến 193,4 giây, đạt 54,8% của 352,7 giây. | Khớp | Khớp |
| 4 | HV344230 × d08-r1-v01 | không | 64,5% → chưa (cộng thẳng 112%) | Chưa xem hết. Hợp đoạn chỉ phủ 0–180,6 giây, đạt 64,5% của 279,9 giây. Các lần phát lại nằm trong đoạn này. | Khớp | Khớp |
| 5 | HV2FBEA3 × d12-r1-v04 | có | 100,0% → xem hết | Xem hết. Hai đoạn 0–185,1 và 185,1–230 nối nhau, phủ đủ 230 giây. | Khớp | Khớp |
| 6 | HVFF3C3A × d03-r2-v05 | có | 100,0% → xem hết | Xem hết. Các đoạn nối ở 3,7, 49,2 và 155,9, phủ đủ 0–197,9 giây. Dòng flush rỗng không thêm thời lượng. | Khớp | Khớp |
| 7 | HV063625 × d04-r3-v04 | có | 100,0% → xem hết | Xem hết. Ghép 0–112,6, 112,6–143,3 và 143,3–150,4 được trọn 150,4 giây. Các dòng chuyển tab rỗng không thêm đoạn. | Khớp | Khớp |
| 8 | HV702F6E × d04-r3-v04 | có | 100,0% → xem hết (cộng thẳng 116%) | Xem hết. Đoạn 88,5–112,6 nằm trong 0–112,6. Ghép tiếp 112,6–150,4 được trọn 150,4 giây. | Khớp | Khớp |
| 9 | HVC3A4A2 × d07-r2-v02 | có | 100,0% → xem hết (cộng thẳng 116%) | Xem hết. Hai đoạn 0–41,2 và 3,9–177,5 chồng nhau. Ghép thêm 177,5–227,3 được trọn 227,3 giây. | Khớp | Khớp |
| 10 | HV6DCDA4 × d26-r1-v04 | không | 0,0% → chưa | Chưa xem hết. Chỉ có lần mở. Log ghi 0/628,2 giây dưới dạng đoạn đã phát. | Khớp | Khớp |

**Kết quả mẫu ngẫu nhiên:** khớp A 10/10 và khớp B 10/10. Cả hai luật cho cùng kết luận trong mẫu này.

Lưu ý: mẫu ngẫu nhiên này rơi vào ít ca khó. Cặp 4 là ca đáng đọc nhất: cộng thẳng 112% nhưng hợp đoạn chỉ 64,5%. Vì vậy có thêm bảng ca khó chọn có chủ đích ngay dưới.

### Ca khó chọn có chủ đích

Không ngẫu nhiên: mỗi loại lấy 1 cặp trong nhóm cặp cùng loại (`random_state = 20`). Dấu vết 04 của từng cặp in ở cuối [analysis/kiem_tay_10cap.md](analysis/kiem_tay_10cap.md).

| # | Loại | ma_hv × video | Luật A (ended) | Luật B (hợp đoạn) | Cộng thẳng | Tua · tua vào 5% cuối | Kết luận tay | Khớp A | Khớp B |
|---|---|---|---|---|---|---|---|---|---|
| K1 | Có `video_ended` nhưng hợp đoạn <50% (1 trong 60 cặp) | HV17810A × d09-r2-v02 | có | 43,2% → chưa | 43,2% | 3 · 0 | Chưa xem hết. Sau ba lần tua tới 123,7 giây, hai đoạn ghi được chỉ phủ 123,7–217,7. Tổng 94,0/217,7 giây (43,2%) dù có sự kiện tới cuối. | Lệch | Khớp |
| K2 | Cộng thẳng >100% (1 trong 926 cặp; chọn cặp có hợp đoạn <90% để thấy chỗ hai cách lệch) | HV0E5CE2 × d27-r1-v02 | có | 62,5% → chưa | 103,8% | 31 · 0 | Chưa xem hết. Gộp các đoạn chồng nhau được 157,6–420,4, tức 262,8/420,4 giây (62,5%). Cộng lặp phần cuối làm số vượt 100%. | Lệch | Khớp |
| K3 | Hợp đoạn ≥90% mà không có `video_ended` (1 trong 152 cặp) | HVAB72D7 × d02-r2-v02 | không | 96,8% → xem hết | 160,0% | 3 · 0 | Xem hết. Ghép 0–152,2 với 152,2–186,2 được 186,2/192,4 giây (96,8%). Đoạn 70,2–186,2 đã nằm trong hợp đoạn. Không cần sự kiện tới cuối để đạt ngưỡng 90%. | Lệch | Khớp |

**Kết quả ca khó:** khớp A 0/3 và khớp B 3/3. K1 và K2 có sự kiện tới cuối nhưng độ phủ dưới 90%. K3 đủ độ phủ dù thiếu sự kiện tới cuối.

## Đối chiếu với AI (Bước 4)

Hai câu trả lời dưới đây do Codex tính trực tiếp từ CSV gốc bằng cách đếm sự kiện, trước khi áp bộ lọc và định nghĩa KPI của nhóm.

**Câu hỏi 1:** "Bao nhiêu % người học xem hết video?"
- **Câu trả lời của AI (nguyên văn)**

  > **36,0% (214/594)** người từng mở video có ít nhất một sự kiện `video_ended`. Mình đếm người có mã trong `01_learners.csv` và từng mở video trong `04_video_events.csv`, trên toàn bộ log. Ở đây mình dùng `video_ended` để xác định một người đã xem hết ít nhất một video.

- Số của chúng tôi (tùy câu hỏi hiểu theo nghĩa nào):
  - theo cặp người×video, hợp đoạn ≥90%: **2.010/4.905 = 41,0%** (theo `video_ended`: 39,8%);
  - theo người, có ≥1 video xem hết: **195/583 = 33,4%** (mẫu số là người có mở ≥1 video có độ dài);
  - theo lượt mở: 22,3%.
- **Khác ở đâu.** Cả 36,0% và 33,4% đều tính theo người. Codex lấy cả tài khoản bị nhóm loại và các lượt mở video thiếu độ dài, rồi dùng `video_ended` để kết luận. Tỷ lệ 33,4% áp dụng bộ lọc N1-B, dùng mẫu số 583 người có mở video có độ dài và yêu cầu ít nhất một video phủ ≥90% sau khi gộp đoạn trùng. Trên cùng 583 người, dùng `video_ended` cho **209/583 = 35,8%**. Cách so này cho thấy riêng việc đổi luật đã làm tỷ lệ đổi **2,4 điểm phần trăm**. Luật B phù hợp hơn với tiêu chí độ phủ nội dung, như ba ca khó minh họa. Tỷ lệ 41,0% dùng đơn vị cặp người × video.

**Câu hỏi 2:** "Bao nhiêu % người học dùng trợ giảng AI?"
- **Câu trả lời của AI (nguyên văn)**

  > **14,1% (299/2.115)** tài khoản có ít nhất một tin trong `05_tutor_chat.csv`. Mình chia số tài khoản có tin cho toàn bộ tài khoản trong `01_learners.csv`, tính trên toàn kỳ và tính cả tin do nút tự điền.

- Số của chúng tôi (mẫu số = 588 người hoạt động, chat từ 06/10):
  - **định nghĩa chính, chỉ tin tự viết: 175/588 = 29,8%**;
  - phương án tính cả tin bấm nút: 204/588 = 34,7%. 29 người **chỉ** có tin bấm nút;
  - nếu lấy cả chat trước 06/10 (lệch khoảng với mẫu số): tự viết 185/588 = 31,5%, cả bấm nút 214/588 = 36,4%. Không dùng;
  - nếu chia cho toàn bộ tài khoản sau lọc: 175/2.035 = 8,6%.
- **Khác ở đâu.** Codex dùng toàn bộ danh sách tài khoản, gồm cả tài khoản chưa hoạt động và tài khoản bị nhóm loại. Tử số dùng toàn kỳ và tính cả tin bấm nút. KPI 29,8% dùng 588 người hoạt động sau lọc và chỉ tính tin tự viết từ 06/10 đến 30/11, cùng khoảng với mẫu số. Trên cùng 588 người và cùng kỳ, tính cả tin bấm nút cho **34,7%**, cao hơn **4,9 điểm phần trăm**. KPI 29,8% phù hợp hơn để đo tỷ lệ người hoạt động chủ động nhắn AI.

## Dashboard (Bước 5)

**Ảnh dashboard:** [dashboard/dashboard.png](dashboard/dashboard.png) · **Nguồn:** [dashboard/dashboard.html](dashboard/dashboard.html). File HTML chỉ chứa bảng tổng hợp: thẻ KPI, đường video, số tin theo ngay_hoc × 60 giây, Sổ theo ngày, cohort, số theo tuần (bằng chứng insight 1), so sánh N1 (phụ lục).

![Dashboard](dashboard/dashboard.png)

### A. Tổng quan (6 thẻ)

| Thẻ | Con số | Định nghĩa | Mẫu số | So sánh | Output / outcome |
|---|---|---|---|---|---|
| North Star · WPL | **60** | Có ≥1 video xem ≥90% (hợp đoạn) hoặc ≥1 bản viết Sổ (`che_do = viet`) được nhận xét trong tuần 23–29/11 | 137 người có hoạt động học trong tuần → 60/137 = 43,8% | Tuần 16/11: 94/141 = 66,7% | Outcome (proxy) |
| Retention tuần 1 | **30,8%** | Cohort tuần của dấu vết đầu; quay lại = có hoạt động học (L12) ở tuần kế tiếp | 504 người mới từ 06/10 (cohort đủ 1 tuần quan sát), tử số 155 | Cohort 09/11: 111/352 = 31,5% · cohort 02/11: 33/71 = 46,5% | Retention |
| Activation D7 | **31,2%** | Người mới xem hết ≥1 video trong 7 ngày | 507 người mới có dấu vết đầu 06/10–23/11, tử số 158 | Cohort 09/11: 120/352 = 34,1% · cohort 12/10: 8/51 = 15,7% | Activation |
| Video · cặp xem hết | **41,0%** | Hợp đoạn ≥90% độ dài | 4.905 cặp người×video có `video_opened` từ 06/10 (đã loại 31 cặp của 6 video thiếu độ dài), tử số 2.010 | Trước 16/11: 34,9% · từ 16/11: 49,3% · canh chừng 8,6% lần dừng trong 10 giây sau lời hỏi ngược | Output |
| Trợ giảng AI (tự viết) | **29,8%** | ≥1 tin không phải câu tự điền, chat từ 06/10 | 588 người hoạt động từ 06/10, tử số 175 | Tính cả bấm nút: 204/588 = 34,7% | Output |
| Sổ · viết ≥1 ý | **8,0%** | Có bản viết (`che_do = viet`) trong 07 hoặc `so_hieu_bai_reviewed` | 313 người hoạt động từ 17/11, tử số 25 | Mở tab: 112/313 = 35,8% · viết/mở: 25/112 = 22,3% | Outcome (proxy) |

### B. Theo tính năng

Chỉ giữ biểu đồ trả lời câu hỏi của sếp; mỗi biểu đồ có một dòng "Trả lời câu hỏi" trên ảnh.

| Biểu đồ | Trả lời câu hỏi | Đọc ra |
|---|---|---|
| **Video · độ phủ theo vị trí:** % cặp có đoạn đã phát (trong log) phủ mốc x% độ dài | Đoạn nào của video được log ghi là đã phát? (proxy cho "bỏ dở ở đâu") | 40,6% cặp có `video_opened` nhưng **log không ghi đoạn phát nào** (1.993/4.905), nên đường bắt đầu ở khoảng 59%. Sau đó gần như phẳng: 51% ở mốc 10%, 46% ở mốc 50%, 43% ở mốc 90%. Đây là **độ phủ trong log**, không phải đường "người còn xem": tua qua cũng để lại khoảng trống, và thiếu flush thì trông như không xem |
| **Trợ giảng AI:** scatter `vi_tri_trong_video_giay` × `ngay_hoc` | Người học hỏi AI lúc nào, ở đoạn nào của bài? | 1.249/1.564 tin có vị trí. Tin dồn ở ngày học 1–9 và trong khoảng 0–250 giây đầu. Câu tự điền (cam, 403 tin) tụ thành cột ở một vài vị trí, đúng các câu gợi ý trên slide |
| **Sổ hiểu bài:** theo ngày từ 17/11 | Từ ngày ra mắt, bao nhiêu người dùng và dùng tới đâu? | Mỗi ngày 4–11 người mở sổ, đỉnh 45 người ngày 27/11. Người viết và được nhận xét chỉ 0–9 người/ngày |
| **Retention:** heatmap % cohort tuần | Người mới của mỗi tuần còn quay lại học ở tuần 1, 2, 3 không? | Cohort 02/11 giữ 46,5% ở tuần 1, cohort 09/11 (352 người) chỉ 31,5% |

Biểu đồ "tăng trưởng bề mặt vs retention" đã chuyển xuống dưới phần B, ghi là **bằng chứng cho insight 1**.

### C. Phân nhóm người dùng (Chặng 4)

Đã vẽ trên dashboard: ba nhóm theo số ngày có hoạt động học và mức chủ động (Ghé qua 456 · Học đều 81 · Học chủ động 51, trên 588 người hoạt động), so với ba tính năng. Định nghĩa, bảng số và đọc kết quả ở [4-segments.md](4-segments.md).

### Ba insight

| # | Điều thấy (có số) | Vì sao có thể như vậy | Nên làm gì hoặc kiểm gì tiếp |
|---|---|---|---|
| 1 | **Tăng trưởng bề mặt che retention** (theo slide 15, ví dụ Viddy). Tuần 09/11 có 352 người mới (352/560 = 63% tổng cohort từ 06/10), WAU học lên 265. Nhưng cohort này chỉ giữ **31,5%** sang tuần 1 (111/352), thấp hơn cohort 02/11 (**46,5%**, 33/71). WAU học sau đó còn 141 rồi 137. **Kiểm H1:** người đạt ≥90% một video ngay trong tuần 0 có hoạt động học ở tuần 1 là **56,4%** (75/133), người không đạt chỉ **21,6%** (80/371). Đây là tương quan, không phải nhân quả. Bằng chứng: biểu đồ "Insight 1 · Tăng trưởng bề mặt" dưới phần B | Đợt nhập lớp 05/11 kéo vào cả người chưa có nhu cầu. Theo slide 33 ("you can't fix bad retention"): ai không chạm được giá trị ở tuần 0 thì gần như không quay lại. Nhắc nhở hay chuỗi ngày (nurture, slide 21–24) chỉ khuếch đại nhu cầu có sẵn, không tạo ra nhu cầu | Đầu tư vào **tuần đầu chạm được core value** (xem hết một video, viết một ý), không đầu tư vào thông báo. Theo dõi M5 (Day 0) và M2 (D7) theo từng cohort. Kiểm H1 kỹ hơn bằng cách so trong cùng nhóm lớp, vì người chăm có thể vừa xem hết sớm vừa quay lại |
| 2 | **Khoảng hụt lớn nhất của video nằm ở chỗ có mở mà log không ghi đoạn phát nào, chưa chắc là người học bỏ dở.** 40,6% cặp người×video có `video_opened` nhưng **log không có đoạn phát nào** (1.993/4.905). 507/583 người có ít nhất một cặp như vậy. Cặp nào đã có đoạn trong log thì độ phủ theo vị trí gần như phẳng (51% → 43% từ mốc 10% tới 90%). Chỉ 1,5% cặp loại này có mọi lượt mở là "xem tiếp" (`mo_tu_giay > 0`) | Hai khả năng mà log chưa tách được: (a) **hành vi thật**: mở rồi đi (lướt danh sách); (b) **thiếu dữ liệu**: có xem nhưng trình phát không gửi flush, vì 61,2% cặp loại này không có dòng flush nào và 31,7% chỉ có flush `hidden`. Data không có sự kiện "play" (Chặng 1). Vì vậy **không kết luận "vấn đề nằm ở bấm phát"** | Thêm sự kiện **`video_play`** (tracking còn thiếu). Kiểm thời gian từ `video_opened` tới dòng tiếp theo. Không dùng "số lượt mở" làm KPI, vì đó là Bad NSM (slide 9) |
| 3 | **Kiểm H2: người trả lời bạn học AI xem hết nhiều hơn, nhưng trigger hầu như không ai đáp.** Reply giới hạn 06/10–30/11, cùng kỳ với video. Cặp của người từng reply xem hết **56,1%** (387/690), của người chưa từng reply **38,5%** (1.623/4.215). Trong cùng người đã từng reply: ngày học có reply xem hết 74,5% (172/231), ngày học không reply 46,8% (215/459). Nhưng chỉ **1,74%** lời hỏi ngược được đáp (98/5.648). Lần dừng trong 10 giây sau lời hỏi ngược là 8,6%, so với mốc giả 3,6% (M6; trùng thời điểm, không chứng minh do AI) | H2 **đúng về tương quan, chưa chứng minh nhân quả**: người chăm thì vừa xem hết vừa reply. Theo slide 44, bạn học AI chỉ tốt khi phục vụ core loop; hiện nó chủ yếu là trigger bị bỏ qua, và có dấu hiệu trùng với lần dừng video | A/B: giảm số lần hỏi ngược và chỉ hỏi ở mốc cuối mỗi ý. Đo M7 (reply) cùng M6 và % xem hết làm chỉ số canh chừng. Xin dev xác nhận `06.thoi_diem_vn` ghi lúc lời hiện ra (Chặng 1 thấy giờ lệch) |

**Giả thuyết ở Bước 1 được kiểm:**
- **H1 đúng về tương quan:** đạt ≥90% một video trong tuần 0 → hoạt động học ở tuần 1 là 75/133 = 56,4%, so với 80/371 = 21,6%. Chưa chứng minh nhân quả. (Bản trước dùng Activation D7 cho ra 63,1% so với 16,1%, nhưng khung 7 ngày tràn sang tuần 1 nên bị rò: lượt xem hết ở tuần 1 vừa là activation vừa là "quay lại".)
- **H2 đúng về tương quan, chưa đủ để nói nhân quả:** insight 3.
- **H3 chưa đủ data:** Sổ ra mắt 17/11, chỉ có 1 cặp tuần quan sát được. Trong 141 người hoạt động học tuần 16–22/11, chỉ 6 người viết Sổ, và 1/6 quay lại tuần 23–29/11, so với 44/135 = 32,6% người không viết. Mẫu 6 người quá nhỏ để kết luận.

## Phát hiện về data trong lúc tính (ghi cho Chặng 4 · tracking còn thiếu)
- **`06.vi_tri_trong_video_giay` trống ở 99,0% dòng** (16.416/16.577), trái với mô tả "lời hiện ở giây nào". Ghép lời AI với vị trí video theo giây ra **0** khớp, nên M6 phải ghép theo thời gian, và số phụ thuộc vào cửa sổ (5/10/30 giây cho 2,8% / 8,6% / 24,8%). **Dùng ở Chặng 4:** không phân nhóm được theo "AI hỏi ở giây nào"; cần xin dev ghi lại cột này (cùng với giờ lời AI hiện ra) thì mới đo chính xác lời hỏi ngược có làm dừng video không.
- Không có sự kiện `video_play`. Mức chấm "Hiểu tốt" của Sổ không có cột riêng. Không có sự kiện đánh giá câu trả lời của Snoop (Chặng 1).

## Số đã đổi so với bản nháp

Hai nguồn đổi: (1) thống nhất định nghĩa "% dùng AI" (chat cùng khoảng với mẫu số); (2) luật "hoạt động học" L12 bỏ tin bấm nút và các sự kiện mở/đóng Sổ. Mọi số khác (WPL, Activation, % xem hết, Sổ, M6, M7, H2) không đổi ở lượt đó.

| Chỗ | Bản nháp | Bản này | Vì sao |
|---|---|---|---|
| N2-B · % dùng AI | 185/588 = 31,5% | **175/588 = 29,8%** | Bản nháp lấy chat toàn kỳ cho mẫu số từ 06/10 |
| N2-B2 · % dùng AI | 178/572 = 31,1% | 172/572 = 30,1% | Như trên |
| Retention W1 (M4, thẻ A, N5-B) | 156/504 = 31,0% | **155/504 = 30,8%** | L12 |
| Retention W2 | 90/481 = 18,7% | 84/481 = 17,5% | L12 |
| Cohort 09/11 · W1 | 112/352 = 31,8% | 111/352 = 31,5% | L12 |
| Người-ngày không có hoạt động học | 958/2.039 = 47,0% | 990/2.039 = 48,6% | L12 |
| WAU học tuần 09/11 · 16/11 · 23/11 | 266 · 144 · 149 | 265 · 141 · 137 | L12 |
| WPL / WAU học tuần 09/11 · 16/11 · 23/11 | 44,4% · 65,3% · 40,3% | 44,5% · 66,7% · 43,8% | Mẫu số WAU học đổi; WPL (118 · 94 · 60) giữ nguyên |
| M3 · số người-tuần có hoạt động học | 661 | 645 | L12 |
| M3 · video xem hết / người-tuần | TB 3,0 | TB 3,1 | L12 |
| M3 · người-tuần có ≥1 video xem hết | 290/661 = 43,9% | 290/645 = 45,0% | L12 |
| M3 · dùng ≥2 tính năng | 277/661 = 41,9% | 202/645 = 31,3% | L12: mở Sổ và bấm nút AI không còn tính là dùng tính năng |
| H1 · W1 của người không activate | 57/347 = 16,4% | 56/347 = 16,1% | L12 |
| M5 · W1 của người không đạt Day 0 | 115/409 = 28,1% | 114/409 = 27,9% | L12 |
| H3 · người hoạt động học tuần 16/11; quay lại khi không viết Sổ | 144; 47/138 = 34,1% | 141; 44/135 = 32,6% | L12 |

## Số đã đổi ở lượt rà soát thứ hai (theo đề và từ điển dữ liệu)

| Chỗ | Trước | Sau | Vì sao |
|---|---|---|---|
| H1 (insight 1, kiểm giả thuyết) | Activation D7 → W1: 99/157 = 63,1% vs 56/347 = 16,1% | **Đạt ≥90% trong tuần 0 → W1: 75/133 = 56,4% vs 80/371 = 21,6%** | Khung D7 tràn sang tuần 1, nên bị rò. Activation D7 (158/507 = 31,2%) vẫn là KPI riêng |
| H2 · người từng reply vs chưa | 387/706 = 54,8% vs 1.623/4.199 = 38,7% | **387/690 = 56,1% vs 1.623/4.215 = 38,5%** | Reply giới hạn 06/10–30/11 như video (40 người có reply trong kỳ; trước đó tính 45 người, toàn kỳ) |
| H2 · trong người từng reply: ngày có reply vs không | 172/237 = 72,6% vs 215/469 = 45,8% | **172/231 = 74,5% vs 215/459 = 46,8%** | Như trên |
| N4 · tài khoản không có dấu vết | "1.429 tài khoản chưa từng dùng app" (là 2.115 − 686, trước khi lọc) | **1.362/2.035 toàn kỳ 16/09–30/11 · 1.447/2.035 trong 06/10–30/11** (sau lọc) | Sai mẫu số và không ghi kỳ đo |
| WPL, M8, H3 | `so_hieu_bai_reviewed` mọi `che_do` | Chỉ `che_do = viet` | Đồng bộ với Core Action Card Sổ. **Số không đổi** (60 · 94 · 118; 25/313; 6 người): người có ôn tập được nhận xét đều đã có bản viết |
| Insight 2, biểu đồ video | "không phát giây nào", "vấn đề nằm ở bấm phát", "người học bỏ dở ở đâu" | "log không ghi đoạn phát nào", "độ phủ theo vị trí" | Thiếu đoạn trong log ≠ hành vi thật. Số giữ nguyên (1.993/4.905 = 40,6%) |
| M6 | "dừng do AI hỏi ngược" | "lần dừng trong 10 giây sau lời hỏi ngược" | Log không ghi nguyên nhân dừng. Số giữ nguyên (565/6.576 = 8,6%) |

## Cập nhật từ nhãn Chặng 3 (mẫu 300 tin, nhãn model của nhóm trong `labels.csv`)

Nguồn: [3-labeling/labels.csv](3-labeling/labels.csv) (mẫu ngẫu nhiên 300 tin của 05 sau lọc 80 tài khoản, cả kỳ 16/09–30/11; trên phiếu tay, model prompt v1 khớp nhãn chốt 27/30). Code: [analysis/chang3_dist.py](analysis/chang3_dist.py). Dashboard phần B thêm biểu đồ "Trợ giảng AI · mức hoạt động": mức 0: 35/300 = 11,7% · mức 1: 92/300 = 30,7% · mức 2: 107/300 = 35,7% · mức 3: 43/300 = 14,3% · mức 4: 23/300 = 7,7%.

**Ba giả thuyết, xem lại với nhãn:**

| Giả thuyết | Kiểm được bằng nhãn chưa? | Kết quả / còn chờ gì |
|---|---|---|
| H1 · xem hết trong tuần 0 → quay lại tuần 1 | Không cần nhãn: cả nguyên nhân lẫn kết quả đều là hành vi video | Giữ kết quả Chặng 2 (75/133 = 56,4% so với 80/371 = 21,6%, tương quan). Mẫu 300 tin quá thưa để thêm biến "tin mức ≥2 ở tuần 0" theo cohort; cần nhãn trên toàn bộ 05 |
| H2 · trả lời bạn học AI → xem hết | **Một phần.** Nhãn tách được reply "có ý" (`neu_y_rieng`/`hoi_sau`) với reply ngắn hay lạc (`dap_ngan`/`coc_loc`/`ngoai_bai`) | Reply trong mẫu, từ 06/10: cặp người×video của reply có ý xem hết 17/18 = 94,4%, của reply ngắn 8/10 = 80,0%. Đúng hướng H2, nhưng n quá nhỏ. Chặng 4 bổ sung: ở 4 pro user, tin trả lời lời AI sâu 23/49 = 46,9% so với tin tự hỏi 22/108 = 20,4% (xem [4-segments.md](4-segments.md)) |
| H3 · viết Sổ được nhận xét → quay lại tuần sau | Không: nhãn nằm trên chat, không trên Sổ | Vẫn chờ data: Sổ ra mắt 17/11, mới có 1 cặp tuần (6 người viết) |

**Thẻ "% dùng trợ giảng AI" (175/588 = 29,8%, ≥1 tin tự viết từ 06/10):**
- Định nghĩa đã **không tính** câu có tiền tố nút (64/300 tin mẫu, đều được gắn `bam_nut`). Theo quyết định của nhóm trong agreement.md, `bam_nut` và `coc_loc` **không** tính là "dùng".
- Phần còn lọt vào tử số là tin không có tiền tố nhưng nhãn `bam_nut`/`coc_loc` (chép câu gợi ý, chào hỏi): 13/236 = 5,5% số tin tự viết trong mẫu. Giả định mỗi tin tự viết của một người độc lập và có cùng xác suất 5,5%: khoảng 2 người có mọi tin thuộc hai loại này, thẻ còn **khoảng 173/588 = 29,3%** (−0,5 điểm %). Bỏ thêm `ngoai_bai` thì còn khoảng 168/588 = 28,5%.
- Thẻ gần như không đổi, nên **giữ 29,8%** và ghi chú phương án. Muốn ra số chính xác phải gắn nhãn toàn bộ tin tự viết của 588 người.
