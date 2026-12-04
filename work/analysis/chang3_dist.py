# -*- coding: utf-8 -*-
"""Chặng 3 · Đọc phân bố nhãn model trên mẫu 300 tin của nhóm (work/3-labeling/labels.csv, xem prompt.md).
Chạy sau chang2.py (chang2 ghi work/analysis/tmp/pairs_cov.csv, active_B.csv).
Chỉ in mã, nhãn và số; không in chữ người học."""
import pandas as pd

D, T = "data/", "work/analysis/tmp/"
START = pd.Timestamp("2026-10-06")
AUTO_PREFIX = ("giải thích giúp mình đoạn này trong bài giảng", "vì sao mình chọn sai câu này")
A_ORD = ["coc_loc", "ngoai_bai", "bam_nut", "dap_ngan", "tu_hoi", "hoi_sau", "neu_y_rieng"]
B_ORD = ["hieu_khai_niem", "giai_quyet_bai_tap", "kiem_tra_hieu_bai", "tom_tat_dinh_huong", "tuong_tac_xa_giao", "khac"]
LEVEL = {"coc_loc": 0, "ngoai_bai": 0, "bam_nut": 1, "dap_ngan": 1, "tu_hoi": 2, "hoi_sau": 3, "neu_y_rieng": 4}

lab = pd.read_csv("work/3-labeling/labels.csv")
c = pd.read_csv(D + "05_tutor_chat.csv", encoding="utf-8-sig", parse_dates=["thoi_diem_vn"])
c["auto"] = c.cau_hoc_vien_viet.fillna("").str.strip().str.lower().str.startswith(AUTO_PREFIX)
c["video"] = c.video.str.extract(r"(d\d+-r\d+-v\d+)", expand=False)  # 05 ghi "Day04/d04-r2-v01.txt", 04 ghi "d04-r2-v01"
m = lab.merge(c[["ma_tin", "ma_hv", "video", "kieu", "thoi_diem_vn", "auto"]], on="ma_tin", how="left")
N = len(m)
sheet = pd.read_csv(D + "hand_label_sheet.csv", index_col=False, usecols=["ma_tin"])
print(f"Nguồn: work/3-labeling/labels.csv · {N} tin mẫu từ 05 (lọc 80 tài khoản) · trùng phiếu tay: {int(m.ma_tin.isin(sheet.ma_tin).sum())} tin · "
      f"kỳ {m.thoi_diem_vn.min():%d/%m/%Y}–{m.thoi_diem_vn.max():%d/%m/%Y}")


def dist(col, order):
    t = m[col].value_counts().reindex(order, fill_value=0)
    return pd.DataFrame({"so_tin": t, "pct": (t / N * 100).round(1)})


print("\n## Nhãn A (n =", N, ")"); print(dist("nhan_A", A_ORD).to_string())
print("\n## Nhãn B (n =", N, ")"); print(dist("nhan_B", B_ORD).to_string())
print(f"khac: {(m.nhan_B == 'khac').sum()}/{N} = {(m.nhan_B == 'khac').mean() * 100:.1f}% (mục tiêu <10%)")
print("\n## A × B (số tin)")
print(pd.crosstab(m.nhan_A, m.nhan_B, margins=True, margins_name="tong").reindex(A_ORD + ["tong"]).reindex(columns=B_ORD + ["tong"], fill_value=0).to_string())

m["muc"] = m.nhan_A.map(LEVEL)
lv = m.muc.value_counts().reindex(range(5), fill_value=0)
print("\n## Mức hoạt động (biểu đồ Trợ giảng AI)")
for k, v in lv.items():
    print(f"  mức {k}: {v}/{N} = {v / N * 100:.1f}%")
print(f"  mức ≥2 (chủ động trở lên): {int(lv[2:].sum())}/{N} = {lv[2:].sum() / N * 100:.1f}% · mức ≥3: {int(lv[3:].sum())}/{N} = {lv[3:].sum() / N * 100:.1f}%")

print("\n## Theo kieu (A)")
print(pd.crosstab(m.kieu, m.nhan_A).reindex(columns=A_ORD, fill_value=0).to_string())

# ---- Kiểm luật 10: câu tự điền theo tiền tố khớp bam_nut
auto_m = m[m.auto]
print(f"\nTin có tiền tố nút: {len(auto_m)} · gắn bam_nut {int((auto_m.nhan_A == 'bam_nut').sum())}"
      f" · tin không có tiền tố mà vẫn bam_nut (nghi chép, luật 10): {int(((~m.auto) & (m.nhan_A == 'bam_nut')).sum())}")

# ---- H2 với nhãn: chất lượng reply và xem hết của chính cặp người × video đó
pc = pd.read_csv(T + "pairs_cov.csv")
r = m[(m.kieu == "reply") & (m.thoi_diem_vn >= START)].merge(pc, on=["ma_hv", "video"], how="left")
r["nhom"] = r.nhan_A.map(lambda a: "reply có ý (neu_y_rieng/hoi_sau)" if a in ("neu_y_rieng", "hoi_sau") else "reply ngắn/lạc (dap_ngan/coc_loc/ngoai_bai)")
print("\n## H2 với nhãn: reply trong mẫu (từ 06/10) và cặp người×video có hợp đoạn ≥90%")
for g, x in r.groupby("nhom"):
    k = x["cov"].notna()
    print(f"  {g}: {len(x)} tin · cặp có độ dài {int(k.sum())} · xem hết {int((x['cov'] >= 0.9).sum())}/{int(k.sum())}"
          f" = {(x['cov'] >= 0.9).sum() / max(k.sum(), 1) * 100:.1f}%")
print("  Nhãn A của reply:", r.nhan_A.value_counts().to_dict())

# ---- Thẻ "dùng trợ giảng AI": nếu không tính bam_nut (gồm nghi chép) và coc_loc là "dùng"
B = set(pd.read_csv(T + "active_B.csv").ma_hv)
sw = m[~m.auto]  # tin không có tiền tố nút = đang được tính "tự viết"
q = sw.nhan_A.isin(["bam_nut", "coc_loc"]).mean()
print(f"\n## Thẻ % dùng AI · tỷ lệ tin 'tự viết' (không tiền tố nút) mà nhãn là bam_nut/coc_loc: "
      f"{int(sw.nhan_A.isin(['bam_nut', 'coc_loc']).sum())}/{len(sw)} = {q * 100:.1f}%")
cc = c[c.ma_hv.isin(B) & (c.thoi_diem_vn >= START) & ~c.auto]
n_per = cc.groupby("ma_hv").size()
exp_drop = (q ** n_per).sum()  # giả định mỗi tin độc lập, cùng tỷ lệ q
print(f"  Hiện tại: {len(n_per)}/{len(B)} = {len(n_per) / len(B) * 100:.1f}% (≥1 tin tự viết từ 06/10)")
print(f"  Người chỉ có 1 tin tự viết: {int((n_per == 1).sum())} · 2 tin: {int((n_per == 2).sum())}")
print(f"  Ước số người rơi khỏi tử số (mọi tin đều bam_nut/coc_loc, giả định độc lập): ~{exp_drop:.0f}"
      f" -> ~{len(n_per) - exp_drop:.0f}/{len(B)} = {(len(n_per) - exp_drop) / len(B) * 100:.1f}%")
q0 = sw.nhan_A.isin(["bam_nut", "coc_loc", "ngoai_bai"]).mean()
d0 = (q0 ** n_per).sum()
print(f"  Nếu bỏ thêm ngoai_bai (q = {q0 * 100:.1f}%): ~{len(n_per) - d0:.0f}/{len(B)} = {(len(n_per) - d0) / len(B) * 100:.1f}%")
