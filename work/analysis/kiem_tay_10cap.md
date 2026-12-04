# Kiểm tay 10 cặp người × video (Chặng 2, Bước 4)

Sinh bởi `work/analysis/chang2.py`, `random_state = 20`, lấy từ các cặp của người hoạt động (N1-B, N2-B) có `video_opened` từ 06/10 và video có `do_dai_giay`.
File 04 không có chữ người học. Kết luận ở bảng dưới dựa trên việc đọc trực tiếp các đoạn đã phát trong dấu vết bên dưới và áp dụng ngưỡng 90%. Codex thực hiện lượt đối chiếu này.

| #  | ma_hv    | video      | độ dài (giây) | Luật A: có video_ended | Luật B: hợp đoạn | B ≥90%  | Cộng thẳng (bẫy) | Kết luận tay (xem hết? vì sao)                                                                                                     | Khớp A? | Khớp B? |
| -- | -------- | ---------- | ----------------- | ------------------------ | -------------------- | -------- | ------------------- | -------------------------------------------------------------------------------------------------------------------------------------- | -------- | -------- |
| 1  | HVA01FA2 | d02-r2-v04 | 185.5             | có                      | 100.0%               | xem hết | 107.7%              | Xem hết. Các đoạn nối từ 0 đến 185,5 giây, phủ trọn video. Đoạn 0–4,4 và 131–140,8 đã nằm trong phần được phủ. | Khớp    | Khớp    |
| 2  | HV4056A5 | d03-r2-v02 | 182.4             | không                   | 0.0%                 | chưa    | 0.0%                | Chưa xem hết. Chỉ có lần mở. Log ghi 0/182,4 giây dưới dạng đoạn đã phát.                                               | Khớp    | Khớp    |
| 3  | HV470EA3 | d02-r2-v01 | 352.7             | không                   | 54.8%                | chưa    | 54.8%               | Chưa xem hết. Các đoạn nối từ 0 đến 193,4 giây, đạt 54,8% của 352,7 giây.                                                | Khớp    | Khớp    |
| 4  | HV344230 | d08-r1-v01 | 279.9             | không                   | 64.5%                | chưa    | 112.0%              | Chưa xem hết. Hợp đoạn chỉ phủ 0–180,6 giây, đạt 64,5% của 279,9 giây. Các lần phát lại nằm trong đoạn này.       | Khớp    | Khớp    |
| 5  | HV2FBEA3 | d12-r1-v04 | 230.0             | có                      | 100.0%               | xem hết | 100.0%              | Xem hết. Hai đoạn 0–185,1 và 185,1–230 nối nhau, phủ đủ 230 giây.                                                           | Khớp    | Khớp    |
| 6  | HVFF3C3A | d03-r2-v05 | 197.9             | có                      | 100.0%               | xem hết | 100.0%              | Xem hết. Các đoạn nối ở 3,7, 49,2 và 155,9, phủ đủ 0–197,9 giây. Dòng flush rỗng không thêm thời lượng.             | Khớp    | Khớp    |
| 7  | HV063625 | d04-r3-v04 | 150.4             | có                      | 100.0%               | xem hết | 100.0%              | Xem hết. Ghép 0–112,6, 112,6–143,3 và 143,3–150,4 được trọn 150,4 giây. Các dòng chuyển tab rỗng không thêm đoạn.   | Khớp    | Khớp    |
| 8  | HV702F6E | d04-r3-v04 | 150.4             | có                      | 100.0%               | xem hết | 116.0%              | Xem hết. Đoạn 88,5–112,6 nằm trong 0–112,6. Ghép tiếp 112,6–150,4 được trọn 150,4 giây.                                  | Khớp    | Khớp    |
| 9  | HVC3A4A2 | d07-r2-v02 | 227.3             | có                      | 100.0%               | xem hết | 116.4%              | Xem hết. Hai đoạn 0–41,2 và 3,9–177,5 chồng nhau. Ghép thêm 177,5–227,3 được trọn 227,3 giây.                           | Khớp    | Khớp    |
| 10 | HV6DCDA4 | d26-r1-v04 | 628.2             | không                   | 0.0%                 | chưa    | 0.0%                | Chưa xem hết. Chỉ có lần mở. Log ghi 0/628,2 giây dưới dạng đoạn đã phát.                                               | Khớp    | Khớp    |

**Khớp luật A:** 10/10 · **Khớp luật B:** 10/10

# Ca khó chọn có chủ đích

Không ngẫu nhiên: mỗi loại lấy 1 cặp trong nhóm cặp cùng loại (`random_state = 20`), cùng tập người và cặp như trên. Mục đích là thử luật ở chỗ nó dễ sai nhất.

| #  | Loại ca khó                                | ma_hv    | video      | độ dài (giây) | Luật A: video_ended | Luật B: hợp đoạn | B ≥90%  | Cộng thẳng | Số lần tua · tua vào 5% cuối | Kết luận tay                                                                                                                                                                          | Khớp A? | Khớp B? |
| -- | -------------------------------------------- | -------- | ---------- | ----------------- | -------------------- | -------------------- | -------- | ------------ | --------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------- | -------- |
| K1 | có video_ended nhưng hợp đoạn <50%      | HV17810A | d09-r2-v02 | 217.7             | có                  | 43.2%                | chưa    | 43.2%        | 3 · 0                            | Chưa xem hết. Sau ba lần tua tới 123,7 giây, hai đoạn ghi được chỉ phủ 123,7–217,7. Tổng 94,0/217,7 giây (43,2%) dù có sự kiện tới cuối.                           | Lệch    | Khớp    |
| K2 | cộng thẳng >100% (nhưng hợp đoạn <90%) | HV0E5CE2 | d27-r1-v02 | 420.4             | có                  | 62.5%                | chưa    | 103.8%       | 31 · 0                           | Chưa xem hết. Gộp các đoạn chồng nhau được 157,6–420,4, tức 262,8/420,4 giây (62,5%). Cộng lặp phần cuối làm số vượt 100%.                                         | Lệch    | Khớp    |
| K3 | hợp đoạn ≥90% mà không có video_ended | HVAB72D7 | d02-r2-v02 | 192.4             | không               | 96.8%                | xem hết | 160.0%       | 3 · 0                            | Xem hết. Ghép 0–152,2 với 152,2–186,2 được 186,2/192,4 giây (96,8%). Đoạn 70,2–186,2 đã nằm trong hợp đoạn. Không cần sự kiện tới cuối để đạt ngưỡng 90%. | Lệch    | Khớp    |

**Khớp luật A:** 0/3 · **Khớp luật B:** 3/3

---

# Dấu vết file 04 từng cặp

## Cặp 1 · HVA01FA2 × d02-r2-v04 · độ dài 185.5 giây · 9 dòng

```
       thoi_diem_vn                su_kien mo_tu_giay      cac_doan_da_xem ly_do_ghi so_lan_dung so_lan_chuyen_tab toc_do_phat tua_tu_giay tua_den_giay tua_qua_cau_hoi
2026-11-09 00:48:24           video_opened        0.0                                                                                                                
2026-11-09 00:48:33 video_segments_flushed                           0-4.4     pause         2.0               0.0         1.0                                       
2026-11-09 00:48:37           video_seeked                                                                                             4.4          0.0             0.0
2026-11-09 00:49:39 video_segments_flushed                          0-38.5     pause         1.0               0.0         1.0                                       
2026-11-09 00:50:45 video_segments_flushed                       38.5-93.7    hidden         1.0               1.0         1.0                                       
2026-11-09 00:52:13           video_seeked                                                                                           140.8        131.0             0.0
2026-11-09 00:52:30 video_segments_flushed            93.7-140.8;131-140.8     pause         1.0               0.0         1.0                                       
2026-11-09 00:53:17 video_segments_flushed                     140.8-185.5     ended         0.0               0.0         1.0                                       
2026-11-09 00:53:17            video_ended                                                                                                                           
```

## Cặp 2 · HV4056A5 × d03-r2-v02 · độ dài 182.4 giây · 1 dòng

```
       thoi_diem_vn      su_kien mo_tu_giay cac_doan_da_xem ly_do_ghi so_lan_dung so_lan_chuyen_tab toc_do_phat tua_tu_giay tua_den_giay tua_qua_cau_hoi
2026-11-27 11:58:11 video_opened        0.0                                                                                                           
```

## Cặp 3 · HV470EA3 × d02-r2-v01 · độ dài 352.7 giây · 14 dòng

```
       thoi_diem_vn                su_kien mo_tu_giay cac_doan_da_xem ly_do_ghi so_lan_dung so_lan_chuyen_tab toc_do_phat tua_tu_giay tua_den_giay tua_qua_cau_hoi
2026-11-09 09:19:13           video_opened        0.0                                                                                                           
2026-11-09 09:19:21 video_segments_flushed                                pause         1.0               0.0         1.0                                       
2026-11-09 09:20:26 video_segments_flushed                     0-45.6     pause         5.0               0.0         1.0                                       
2026-11-09 09:20:40 video_segments_flushed                  45.6-56.5     pause         1.0               0.0         1.0                                       
2026-11-09 09:21:07 video_segments_flushed                  56.5-75.3     pause         1.0               0.0         1.0                                       
2026-11-09 09:22:00 video_segments_flushed                                pause         1.0               0.0         1.0                                       
2026-11-09 09:24:03 video_segments_flushed                 75.3-113.4     pause         1.0               0.0         1.0                                       
2026-11-09 09:24:13 video_segments_flushed                113.4-124.1     pause         1.0               0.0         1.0                                       
2026-11-09 09:24:59 video_segments_flushed                124.1-153.1     pause         1.0               0.0         1.0                                       
2026-11-09 09:25:59 video_segments_flushed                153.1-170.2    hidden         2.0               1.0         1.0                                       
2026-11-09 09:27:09 video_segments_flushed                170.2-182.3     pause         1.0               0.0         1.0                                       
2026-11-09 09:27:26 video_segments_flushed                182.3-193.4    hidden         1.0               1.0         1.0                                       
2026-11-09 11:27:27 video_segments_flushed                               hidden         0.0               1.0         1.0                                       
2026-11-17 13:24:35           video_opened        0.0                                                                                                           
```

## Cặp 4 · HV344230 × d08-r1-v01 · độ dài 279.9 giây · 39 dòng

```
       thoi_diem_vn                su_kien mo_tu_giay         cac_doan_da_xem ly_do_ghi so_lan_dung so_lan_chuyen_tab toc_do_phat tua_tu_giay tua_den_giay tua_qua_cau_hoi
2026-11-15 20:30:47           video_opened        0.0                                                                                                                   
2026-11-15 20:30:53 video_segments_flushed                                       hidden         0.0               1.0         1.0                                       
2026-11-15 20:35:25 video_segments_flushed                                       hidden         0.0               1.0         1.0                                       
2026-11-15 21:10:03 video_segments_flushed                              0-3.3    hidden         1.0               1.0         1.0                                       
2026-11-15 21:10:25           video_opened        0.0                                                                                                                   
2026-11-15 21:12:10 video_segments_flushed                            0-105.5     pause         1.0               0.0         1.0                                       
2026-11-15 21:13:37 video_segments_flushed                        105.5-168.4    hidden         0.0               1.0         1.0                                       
2026-11-15 21:13:48           video_seeked                                                                                              180.6        105.5             0.0
2026-11-15 21:14:41 video_segments_flushed            168.4-180.6;105.5-150.8     pause         1.0               0.0         1.0                                       
2026-11-15 21:15:08 video_segments_flushed                                       hidden         0.0               1.0         1.0                                       
2026-11-15 21:19:58 video_segments_flushed                                       hidden         0.0               1.0         1.0                                       
2026-11-15 21:21:54 video_segments_flushed                                       hidden         0.0               1.0         1.0                                       
2026-11-15 21:35:37 video_segments_flushed                                       hidden         0.0               1.0         1.0                                       
2026-11-16 00:51:02 video_segments_flushed                                       hidden         0.0               1.0         1.0                                       
2026-11-16 00:51:04 video_segments_flushed                                       hidden         0.0               1.0         1.0                                       
2026-11-16 00:51:05 video_segments_flushed                                       hidden         0.0               1.0         1.0                                       
2026-11-16 08:50:32           video_opened        0.0                                                                                                                   
2026-11-16 08:50:53 video_segments_flushed                                       hidden         0.0               1.0         1.0                                       
2026-11-16 08:50:54           video_opened        0.0                                                                                                                   
2026-11-16 08:51:23 video_segments_flushed                             0-17.3     pause         1.0               0.0         1.0                                       
2026-11-16 08:52:33 video_segments_flushed                                       hidden         0.0               1.0         1.0                                       
2026-11-16 09:25:34 video_segments_flushed                            17.3-53     pause         1.0               0.0         1.0                                       
2026-11-16 09:26:16 video_segments_flushed                            53-64.6     pause         1.0               0.0         1.0                                       
2026-11-16 09:26:44 video_segments_flushed                          64.6-77.8     pause         2.0               0.0         1.0                                       
2026-11-16 09:28:44 video_segments_flushed                                       hidden         0.0               1.0         1.0                                       
2026-11-16 10:12:01 video_segments_flushed                                       hidden         0.0               1.0         1.0                                       
2026-11-16 10:19:51 video_segments_flushed                                       hidden         0.0               1.0         1.0                                       
2026-11-16 10:19:52 video_segments_flushed                                       hidden         0.0               1.0         1.0                                       
2026-11-16 10:19:54 video_segments_flushed                                       hidden         0.0               1.0         1.0                                       
2026-11-16 10:19:56 video_segments_flushed                                       hidden         0.0               1.0         1.0                                       
2026-11-16 22:58:00           video_opened        0.0                                                                                                                   
2026-11-16 22:58:22 video_segments_flushed                                       hidden         0.0               1.0         1.0                                       
2026-11-16 22:58:24           video_opened        0.0                                                                                                                   
2026-11-16 23:00:30           video_opened        0.0                                                                                                                   
2026-11-16 23:00:38 video_segments_flushed                              0-3.3   unmount         0.0               0.0         1.0                                       
2026-11-16 23:00:54           video_opened        0.0                                                                                                                   
2026-11-16 23:01:03 video_segments_flushed                              0-3.3   unmount         0.0               0.0         1.0                                       
2026-11-17 07:29:25           video_opened        0.0                                                                                                                   
2026-11-17 07:33:01 video_segments_flushed                                       hidden         0.0               1.0         1.0                                       
```

## Cặp 5 · HV2FBEA3 × d12-r1-v04 · độ dài 230.0 giây · 4 dòng

```
       thoi_diem_vn                su_kien mo_tu_giay cac_doan_da_xem ly_do_ghi so_lan_dung so_lan_chuyen_tab toc_do_phat tua_tu_giay tua_den_giay tua_qua_cau_hoi
2026-11-26 15:45:55           video_opened        0.0                                                                                                           
2026-11-26 15:48:06 video_segments_flushed                    0-185.1     pause         2.0               0.0         1.0                                       
2026-11-26 15:48:46 video_segments_flushed                  185.1-230     ended         0.0               0.0         1.0                                       
2026-11-26 15:48:46            video_ended                                                                                                                      
```

## Cặp 6 · HVFF3C3A × d03-r2-v05 · độ dài 197.9 giây · 7 dòng

```
       thoi_diem_vn                su_kien mo_tu_giay cac_doan_da_xem ly_do_ghi so_lan_dung so_lan_chuyen_tab toc_do_phat tua_tu_giay tua_den_giay tua_qua_cau_hoi
2026-11-11 11:37:52           video_opened        0.0                                                                                                           
2026-11-11 11:38:00 video_segments_flushed                      0-3.7    hidden         1.0               1.0         1.0                                       
2026-11-11 11:39:10 video_segments_flushed                               hidden         0.0               1.0         1.0                                       
2026-11-11 11:40:08 video_segments_flushed                   3.7-49.2     pause         4.0               0.0         1.0                                       
2026-11-11 11:42:09 video_segments_flushed                 49.2-155.9     pause         2.0               0.0         1.0                                       
2026-11-11 11:42:45 video_segments_flushed                155.9-197.9     ended         0.0               0.0         1.0                                       
2026-11-11 11:42:45            video_ended                                                                                                                      
```

## Cặp 7 · HV063625 × d04-r3-v04 · độ dài 150.4 giây · 9 dòng

```
       thoi_diem_vn                su_kien mo_tu_giay cac_doan_da_xem ly_do_ghi so_lan_dung so_lan_chuyen_tab toc_do_phat tua_tu_giay tua_den_giay tua_qua_cau_hoi
2026-11-10 12:36:44           video_opened        0.0                                                                                                           
2026-11-10 12:38:52 video_segments_flushed                    0-112.6     pause         1.0               0.0         1.0                                       
2026-11-10 12:39:31 video_segments_flushed                112.6-143.3     pause         1.0               0.0         1.0                                       
2026-11-10 12:39:43 video_segments_flushed                               hidden         0.0               1.0         1.0                                       
2026-11-10 12:42:50 video_segments_flushed                               hidden         0.0               1.0         1.0                                       
2026-11-10 12:43:10 video_segments_flushed                               hidden         0.0               1.0         1.0                                       
2026-11-10 12:48:45 video_segments_flushed                               hidden         0.0               1.0         1.0                                       
2026-11-10 12:52:47 video_segments_flushed                143.3-150.4     ended         0.0               0.0         1.0                                       
2026-11-10 12:52:47            video_ended                                                                                                                      
```

## Cặp 8 · HV702F6E × d04-r3-v04 · độ dài 150.4 giây · 7 dòng

```
       thoi_diem_vn                su_kien mo_tu_giay    cac_doan_da_xem ly_do_ghi so_lan_dung so_lan_chuyen_tab toc_do_phat tua_tu_giay tua_den_giay tua_qua_cau_hoi
2026-11-09 23:32:34           video_opened        0.0                                                                                                              
2026-11-09 23:34:37           video_seeked                                                                                         112.6        104.6             0.0
2026-11-09 23:34:39           video_seeked                                                                                         104.6         95.4             0.0
2026-11-09 23:34:40           video_seeked                                                                                          95.4         88.5             0.0
2026-11-09 23:35:13 video_segments_flushed            0-112.6;88.5-112.6     pause         1.0               0.0         1.0                                       
2026-11-09 23:35:43 video_segments_flushed                   112.6-150.4     ended         0.0               0.0         1.0                                       
2026-11-09 23:35:43            video_ended                                                                                                                         
```

## Cặp 9 · HVC3A4A2 × d07-r2-v02 · độ dài 227.3 giây · 5 dòng

```
       thoi_diem_vn                su_kien mo_tu_giay  cac_doan_da_xem ly_do_ghi so_lan_dung so_lan_chuyen_tab toc_do_phat tua_tu_giay tua_den_giay tua_qua_cau_hoi
2026-11-14 15:09:47           video_opened        0.0                                                                                                            
2026-11-14 15:10:37           video_seeked                                                                                        41.2          3.9             0.0
2026-11-14 15:13:36 video_segments_flushed            0-41.2;3.9-177.5     pause         2.0               0.0         1.0                                       
2026-11-14 15:14:48 video_segments_flushed                 177.5-227.3     ended         0.0               0.0         1.0                                       
2026-11-14 15:14:48            video_ended                                                                                                                       
```

## Cặp 10 · HV6DCDA4 × d26-r1-v04 · độ dài 628.2 giây · 1 dòng

```
       thoi_diem_vn      su_kien mo_tu_giay cac_doan_da_xem ly_do_ghi so_lan_dung so_lan_chuyen_tab toc_do_phat tua_tu_giay tua_den_giay tua_qua_cau_hoi
2026-10-13 18:17:26 video_opened        0.0                                                                                                           
```

## Ca khó K1 · HV17810A × d09-r2-v02 · độ dài 217.7 giây · 13 dòng

```
       thoi_diem_vn                su_kien mo_tu_giay cac_doan_da_xem ly_do_ghi so_lan_dung so_lan_chuyen_tab toc_do_phat tua_tu_giay tua_den_giay tua_qua_cau_hoi
2026-11-17 01:41:07           video_opened        0.0                                                                                                           
2026-11-17 01:41:11           video_seeked                                                                                        0.0         20.8             0.0
2026-11-17 01:41:18           video_seeked                                                                                       20.8         42.9             0.0
2026-11-17 01:41:26           video_seeked                                                                                       42.9        123.7             0.0
2026-11-17 01:42:18 video_segments_flushed                123.7-160.3     pause         2.0               0.0         1.0                                       
2026-11-17 01:43:41 video_segments_flushed                160.3-217.7     ended         0.0               0.0         1.0                                       
2026-11-17 01:43:41            video_ended                                                                                                                      
2026-11-17 01:43:41           video_opened      208.6                                                                                                           
2026-11-17 01:43:42 video_segments_flushed                               hidden         0.0               1.0         1.0                                       
2026-11-17 08:55:33           video_opened        0.0                                                                                                           
2026-11-17 08:55:38 video_segments_flushed                               hidden         0.0               1.0         1.0                                       
2026-11-17 09:02:20 video_segments_flushed                               hidden         0.0               1.0         1.0                                       
2026-11-18 02:18:24           video_opened        0.0                                                                                                           
```

## Ca khó K2 · HV0E5CE2 × d27-r1-v02 · độ dài 420.4 giây · 41 dòng

```
       thoi_diem_vn                su_kien mo_tu_giay         cac_doan_da_xem ly_do_ghi so_lan_dung so_lan_chuyen_tab toc_do_phat tua_tu_giay tua_den_giay tua_qua_cau_hoi
2026-10-15 10:09:56           video_opened        0.0                                                                                                                   
2026-10-15 10:10:01           video_seeked                                                                                                0.0          9.3             0.0
2026-10-15 10:10:02           video_seeked                                                                                                9.3         26.9             0.0
2026-10-15 10:10:06           video_seeked                                                                                               26.9         47.2             0.0
2026-10-15 10:10:07           video_seeked                                                                                               47.2         62.1             0.0
2026-10-15 10:12:26           video_seeked                                                                                               62.1         69.5             0.0
2026-10-15 10:12:26 video_segments_flushed                                        pause         1.0               0.0         1.0                                       
2026-10-15 10:12:27           video_seeked                                                                                               69.5         82.9             0.0
2026-10-15 10:12:29           video_seeked                                                                                               82.9         96.6             0.0
2026-10-15 10:12:30           video_seeked                                                                                               96.6        107.7             0.0
2026-10-15 10:12:31           video_seeked                                                                                              107.7        119.4             0.0
2026-10-15 10:12:32           video_seeked                                                                                              119.4        127.6             0.0
2026-10-15 10:12:34           video_seeked                                                                                              127.6        145.4             0.0
2026-10-15 10:12:35           video_seeked                                                                                              145.4        157.6             0.0
2026-10-15 10:13:23           video_seeked                                                                                              157.6        167.0             0.0
2026-10-15 10:13:37           video_seeked                                                                                              167.0        178.9             0.0
2026-10-15 10:13:38           video_seeked                                                                                              178.9        188.1             0.0
2026-10-15 10:13:39           video_seeked                                                                                              188.1        200.6             0.0
2026-10-15 10:13:55           video_seeked                                                                                              200.6        212.4             0.0
2026-10-15 10:14:02           video_seeked                                                                                              212.4        235.5             0.0
2026-10-15 10:18:37            video_ended                                                                                                                              
2026-10-15 10:18:37 video_segments_flushed                        235.5-420.4     ended         0.0               0.0         1.0                                       
2026-10-15 10:19:50           video_opened      411.4                                                                                                                   
2026-10-15 10:20:09 video_segments_flushed                        411.4-420.4     ended         0.0               0.0         1.0                                       
2026-10-15 10:20:09            video_ended                                                                                                                              
2026-10-15 10:20:18           video_opened      411.4                                                                                                                   
2026-10-15 10:20:21           video_seeked                                                                                              411.4        375.4             0.0
2026-10-15 10:20:27           video_seeked                                                                                              375.4        354.5             0.0
2026-10-15 10:20:28           video_seeked                                                                                              354.5        339.0             0.0
2026-10-15 10:20:29           video_seeked                                                                                              339.0        330.6             0.0
2026-10-15 10:20:30           video_seeked                                                                                              321.5        311.8             0.0
2026-10-15 10:20:30           video_seeked                                                                                              330.6        321.5             0.0
2026-10-15 10:20:31           video_seeked                                                                                              311.8        301.7             0.0
2026-10-15 10:20:34           video_seeked                                                                                              301.7        294.0             0.0
2026-10-15 10:20:36           video_seeked                                                                                              294.0        277.7             0.0
2026-10-15 10:20:37           video_seeked                                                                                              277.7        265.8             0.0
2026-10-15 10:20:41           video_seeked                                                                                              265.8        223.9             0.0
2026-10-15 10:20:45           video_seeked                                                                                              223.9        157.6             0.0
2026-10-15 10:20:52           video_seeked                                                                                              257.2        277.7             0.0
2026-10-15 10:22:21 video_segments_flushed            157.6-257.2;277.7-420.4     ended         0.0               0.0         1.0                                       
2026-10-15 10:22:21            video_ended                                                                                                                              
```

## Ca khó K3 · HVAB72D7 × d02-r2-v02 · độ dài 192.4 giây · 14 dòng

```
       thoi_diem_vn                su_kien mo_tu_giay        cac_doan_da_xem ly_do_ghi so_lan_dung so_lan_chuyen_tab toc_do_phat tua_tu_giay tua_den_giay tua_qua_cau_hoi
2026-11-09 09:34:49           video_opened        0.0                                                                                                                  
2026-11-09 09:34:52 video_segments_flushed                                      hidden         1.0               1.0         1.0                                       
2026-11-09 09:44:08 video_segments_flushed                                      hidden         0.0               1.0         1.0                                       
2026-11-09 09:54:46 video_segments_flushed                                      hidden         0.0               1.0         1.0                                       
2026-11-09 19:36:22 video_segments_flushed                                      hidden         0.0               1.0         1.0                                       
2026-11-10 09:09:04           video_opened        0.0                                                                                                                  
2026-11-16 18:39:11           video_opened        0.0                                                                                                                  
2026-11-16 18:41:25 video_segments_flushed                             0-5.7   unmount         0.0               0.0         1.0                                       
2026-11-16 19:21:19           video_opened        0.0                                                                                                                  
2026-11-16 19:23:07 video_segments_flushed                           0-152.2     pause         2.0               0.0         1.0                                       
2026-11-16 19:23:28           video_seeked                                                                                             186.2        126.7             0.0
2026-11-16 19:23:30           video_seeked                                                                                             126.7         97.8             0.0
2026-11-16 19:23:34           video_seeked                                                                                              97.8         70.2             0.0
2026-11-16 19:23:52 video_segments_flushed            152.2-186.2;70.2-186.2   unmount         1.0               0.0         1.0                                       
```
