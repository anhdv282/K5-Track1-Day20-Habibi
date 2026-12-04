# -*- coding: utf-8 -*-
"""Chặng 4 · Phân nhóm người dùng và chọn 4 pro user.
Dùng lại luật Chặng 2 (import chang2: lọc N1-B 80 tài khoản, người hoạt động N2-B từ 06/10, hoạt động học L12, xem hết = hợp đoạn ≥90%).
Kỳ đo: 06/10–30/11/2026. Ghi:
  work/analysis/chang4_segments.csv  (bảng tổng hợp theo nhóm, cho dashboard phần C; không có chữ người học)
  work/analysis/tmp/pro4_msgs.csv     (toàn bộ tin của 4 pro user để đọc; có chữ -> tmp, không nộp)
Chạy: python work/analysis/chang4.py (sau đó chạy chang2.py để vẽ lại dashboard)."""
import contextlib
import io
import os
import sys

sys.path.insert(0, "work/analysis")
with contextlib.redirect_stdout(io.StringIO()):
    import chang2 as c2  # noqa: E402
import pandas as pd  # noqa: E402

START, END = c2.START, c2.END
l = c2.l
EX = set(l.loc[l.nhom_lop.isin(["dev", "labcoach-k3", "(không ghi)"]), "ma_hv"]) | {"HV0C9965"}
assert len(EX) == 80
_, B, _ = c2.active_sets(EX)
H = sorted(B)
print(f"Người hoạt động (N2-B, có dấu vết từ 06/10, sau lọc 80 tài khoản): {len(H)}")

# ---- số đếm hành vi mỗi người, kỳ 06/10–30/11
t = c2.traces[c2.traces.ma_hv.isin(B) & (c2.traces.thoi_diem_vn >= START) & c2.traces.hoc]
ngay = t.assign(d=t.thoi_diem_vn.dt.date).groupby("ma_hv").d.nunique()
tuan = t.assign(w=c2.wk(t.thoi_diem_vn)).groupby("ma_hv").w.nunique()
c = c2.c05[c2.c05.ma_hv.isin(B) & (c2.c05.thoi_diem_vn >= START)]
tu_viet = c[~c.auto].groupby("ma_hv").size()
bam_nut = c[c.auto].groupby("ma_hv").size()
reply = c[c.kieu == "reply"].groupby("ma_hv").size()
n07 = c2.n07[c2.n07.ma_hv.isin(B)]
e08 = c2.e08[c2.e08.ma_hv.isin(B) & (c2.e08.thoi_diem_vn >= START)]
so_viet = n07[n07.che_do == "viet"].groupby("ma_hv").size()
so_nx = e08[e08.su_kien == "so_hieu_bai_reviewed"].groupby("ma_hv").size()
pairs = c2.pair_table(c2.v04)
pairs = pairs[pairs.ma_hv.isin(B) & pairs.dur.notna() & (pairs.t_open >= START)]
cap = pairs.groupby("ma_hv").size()
xem_het = pairs[pairs["cov"] >= 0.9].groupby("ma_hv").size()

U = pd.DataFrame(index=pd.Index(H, name="ma_hv"))
for k, s in dict(ngay_hoc=ngay, tuan_hoc=tuan, tin_tu_viet=tu_viet, tin_bam_nut=bam_nut, reply_ban_hoc_ai=reply,
                 so_ban_viet=so_viet, so_duoc_nhan_xet=so_nx, cap_video=cap, video_xem_het=xem_het).items():
    U[k] = s.reindex(U.index).fillna(0).astype(int)

# ---- định nghĩa nhóm (chỉ dùng: số ngày học, tin tự viết, reply bạn học AI, Sổ được nhận xét)
reg = U.ngay_hoc >= 3
chu_dong = (U.tin_tu_viet >= 5) | (U.reply_ban_hoc_ai >= 2) | (U.so_duoc_nhan_xet >= 1)
U["nhom"] = "1 · Ghé qua"
U.loc[reg & ~chu_dong, "nhom"] = "2 · Học đều"
U.loc[reg & chu_dong, "nhom"] = "3 · Học chủ động (pro user)"
print("\nLuật: Ghé qua = <3 ngày có hoạt động học (L12) · Học đều = ≥3 ngày, chưa chủ động · "
      "Học chủ động = ≥3 ngày VÀ (≥5 tin tự viết HOẶC ≥2 lần trả lời bạn học AI HOẶC ≥1 bản Sổ được nhận xét)")
print("Phân bố số ngày học:", U.ngay_hoc.value_counts().sort_index().to_dict())

g = U.groupby("nhom")
S = pd.DataFrame({
    "so_nguoi": g.size(),
    "pct_nguoi_hd": (g.size() / len(U) * 100).round(1),
    "ngay_hoc_tb": g.ngay_hoc.mean().round(1),
    "tuan_hoc_tb": g.tuan_hoc.mean().round(1),
    # video: KHÔNG dùng để chia nhóm
    "cap_video": g.cap_video.sum(),
    "cap_xem_het": g.video_xem_het.sum(),
    "video_xem_het_tb": g.video_xem_het.mean().round(1),
    "nguoi_co_xem_het": g.video_xem_het.apply(lambda s: int((s > 0).sum())),
    # AI
    "tin_tu_viet_tb": g.tin_tu_viet.mean().round(1),
    "tin_bam_nut_tb": g.tin_bam_nut.mean().round(1),
    "nguoi_tu_viet": g.tin_tu_viet.apply(lambda s: int((s > 0).sum())),
    "nguoi_reply_ai": g.reply_ban_hoc_ai.apply(lambda s: int((s > 0).sum())),
    # Sổ
    "nguoi_viet_so": g.so_ban_viet.apply(lambda s: int((s > 0).sum())),
    "nguoi_so_nhan_xet": g.so_duoc_nhan_xet.apply(lambda s: int((s > 0).sum())),
})
S["pct_cap_xem_het"] = (S.cap_xem_het / S.cap_video * 100).round(1)
pd.set_option("display.width", 250)
print("\n## Nhóm × ba tính năng (kỳ 06/10–30/11; người hoạt động N2-B)")
print(S.to_string())
S.to_csv("work/analysis/chang4_segments.csv")

pro = U[U.nhom.str.startswith("3")]
print(f"\nPro user: {len(pro)} người · theo điều kiện: ≥5 tin tự viết {int((pro.tin_tu_viet >= 5).sum())}, "
      f"≥2 reply {int((pro.reply_ban_hoc_ai >= 2).sum())}, Sổ được nhận xét {int((pro.so_duoc_nhan_xet >= 1).sum())}")
nl = l.set_index("ma_hv").nhom_lop
print("Nhóm lớp của pro user:", nl.reindex(pro.index).value_counts().to_dict())
print("Kiểm 'nhiều vì bấm nút': pro có tin bấm nút > tin tự viết:", int((pro.tin_bam_nut > pro.tin_tu_viet).sum()),
      "· tin tự viết trung vị:", int(pro.tin_tu_viet.median()))

# ---- pro user nhiều tin tự viết có sâu không? nhãn A của mẫu 300 (labels.csv) theo nhóm
lab = pd.read_csv("work/3-labeling/labels.csv").merge(c2.c05[["ma_tin", "ma_hv"]], on="ma_tin")
lab["nhom"] = lab.ma_hv.map(U.nhom)
lab["sau"] = lab.nhan_A.isin(["hoi_sau", "neu_y_rieng"])
print("\n## Mẫu 300 tin đã gắn nhãn (labels.csv), theo nhóm của người gửi")
for k, x in lab[lab.nhom.notna()].groupby("nhom"):
    print(f"  {k}: {len(x)} tin · hoi_sau+neu_y_rieng {int(x.sau.sum())}/{len(x)} = {x.sau.mean() * 100:.1f}%"
          f" · coc_loc+ngoai_bai {int(x.nhan_A.isin(['coc_loc', 'ngoai_bai']).sum())}/{len(x)}")

# ---- chọn 4 pro user: nhiều tin tự viết nhất (hoà thì theo số ngày học, rồi mã)
top = pro.sort_values(["tin_tu_viet", "ngay_hoc"], ascending=False).head(4)
print("\n## 4 pro user (nhiều tin tự viết nhất trong nhóm pro)")
print(top.assign(nhom_lop=nl.reindex(top.index)).drop(columns="nhom").to_string())
m = c2.c05[c2.c05.ma_hv.isin(top.index)].sort_values(["ma_hv", "thoi_diem_vn"])
cols = ["ma_tin", "ma_hv", "thoi_diem_vn", "ngay_hoc", "video", "vi_tri_trong_video_giay", "kieu", "agent_duoc_goi",
        "loi_ai_dang_duoc_tra_loi", "cau_hoc_vien_viet", "cau_ai_tra_loi", "dang_lam_bai", "auto"]
os.makedirs("work/analysis/tmp", exist_ok=True)
m[cols].to_csv("work/analysis/tmp/pro4_msgs.csv", index=False)
print("Tin của 4 người (toàn kỳ, mọi tin):", m.groupby("ma_hv").size().to_dict(), "-> work/analysis/tmp/pro4_msgs.csv")
for h in top.index:
    th = c2.traces[(c2.traces.ma_hv == h) & c2.traces.hoc]
    hrs = th.thoi_diem_vn.dt.hour
    days = th.thoi_diem_vn.dt.date
    so = c2.n07[c2.n07.ma_hv == h]
    pv = pairs[pairs.ma_hv == h]
    print(f"  {h}: ngày học {days.nunique()} ({days.min():%d/%m}→{days.max():%d/%m}) · giờ học hay gặp "
          f"{hrs.value_counts().head(3).index.tolist()} · video mở {len(pv)}, xem hết {int((pv['cov'] >= 0.9).sum())}"
          f" · Sổ {len(so)} bản (che_do {so.che_do.value_counts().to_dict()}) · ngày_hoc của tin: "
          f"{sorted(m[m.ma_hv == h].ngay_hoc.dropna().astype(int).unique().tolist())}")
U.to_csv("work/analysis/tmp/users_seg.csv")

# ---- nhãn A cho MỌI tin của 4 pro user (Claude Opus 5.5 đọc và gắn theo bộ A + 11 luật; luật 10 dò bằng code)
LEVEL = {"coc_loc": 0, "ngoai_bai": 0, "bam_nut": 1, "dap_ngan": 1, "tu_hoi": 2, "hoi_sau": 3, "neu_y_rieng": 4}
try:
    p4 = pd.read_csv("work/analysis/chang4_pro4_labels.csv")
except FileNotFoundError:
    p4 = None
if p4 is not None:
    print("\n## Nhãn A của 4 pro user (mọi tin, toàn kỳ) · nguồn work/analysis/chang4_pro4_labels.csv")
    p4["muc"] = p4.nhan_A.map(LEVEL)
    tab = pd.crosstab(p4.ma_hv, p4.nhan_A).reindex(columns=list(LEVEL), fill_value=0).reindex(top.index)
    tab["tong"] = tab.sum(axis=1)
    tab["sau_3_4"] = tab.hoi_sau + tab.neu_y_rieng
    tab["pct_sau"] = (tab.sau_3_4 / tab.tong * 100).round(1)
    tab["muc0"] = tab.coc_loc + tab.ngoai_bai
    print(tab.to_string())
    s = tab.sum()
    print(f"Cả 4 người: sâu (hoi_sau+neu_y_rieng) {int(s.sau_3_4)}/{int(s.tong)} = {s.sau_3_4 / s.tong * 100:.1f}% · "
          f"mức 0 {int(s.muc0)}/{int(s.tong)} = {s.muc0 / s.tong * 100:.1f}%")
    rr = p4.merge(c2.c05[["ma_tin", "kieu"]], on="ma_tin")
    for k, x in rr.groupby(rr.kieu == "reply"):
        print(f"  {'reply bạn học AI/Snoop' if k else 'question/mention'}: sâu {int(x.muc.ge(3).sum())}/{len(x)} = {x.muc.ge(3).mean() * 100:.1f}%")

# ---- so pro với nhóm khác ở chỉ số KHÔNG dùng để chia nhóm
print("\n## So sánh ở chỉ số không dùng để chia nhóm")
for k in S.index:
    print(f"  {k}: cặp xem hết {int(S.loc[k, 'cap_xem_het'])}/{int(S.loc[k, 'cap_video'])} = {S.loc[k, 'pct_cap_xem_het']}% · "
          f"người reply bạn học AI {int(S.loc[k, 'nguoi_reply_ai'])}/{int(S.loc[k, 'so_nguoi'])}")
