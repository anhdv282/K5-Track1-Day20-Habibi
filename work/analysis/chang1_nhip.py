"""Chặng 1 · tính số cho phần "Kết luận nhịp" trong work/1-product.md.

Chạy từ gốc repo:  python work/analysis/chang1_nhip.py
Chỉ đọc data/, không ghi file nào. Cần pandas.
Lọc tạm ở Chặng 1: bỏ nhom_lop = dev, labcoach-k3 (Chặng 2 lọc kỹ hơn).
"""
import pandas as pd

D = "data/"
rd = lambda f, **k: pd.read_csv(D + f, encoding="utf-8-sig", **k)

# --- nhóm người học ---------------------------------------------------------
l = rd("01_learners.csv")
l["nhom_lop"] = l.nhom_lop.fillna("(không ghi)")


def nhom(r):
    if r.nhom_lop in ("dev", "labcoach-k3"):
        return "loai"
    if r.nhom_lop.startswith("AI20K"):
        return "AI20K (khoa trống)"
    if r.khoa == "K4":
        return "K4 (3A/3B)"
    if r.khoa == "L2-L3":
        return "L2-L3 (2A/2B)"
    return "(không ghi)"


l["nhom"] = l.apply(nhom, axis=1)
bad = set(l.loc[l.nhom == "loai", "ma_hv"])
pct = lambda a, b: f"{a}/{b} = {a / b * 100:.1f}%"

# --- 02: session_started -----------------------------------------------------
s = rd("02_app_sessions.csv", parse_dates=["thoi_diem_vn"])
ss = s[(s.su_kien == "session_started") & ~s.ma_hv.isin(bad)].copy()
t = ss.thoi_diem_vn
ss["dow"], ss["h"], ss["d"] = t.dt.day_of_week, t.dt.hour, t.dt.date
ss["wk"] = t.dt.to_period("W-SUN")  # tuần T2–CN
N = len(ss)
print("== 02 session_started (sau lọc dev, labcoach-k3)")
print("phiên", N, "· người", ss.ma_hv.nunique(), "·", t.min(), "→", t.max())
print("T2+T3", pct(ss.dow.isin([0, 1]).sum(), N), "· T7+CN", pct(ss.dow.isin([5, 6]).sum(), N))
print("06:00–10:59", pct(ss.h.between(6, 10).sum(), N), "· 06:00–11:59", pct(ss.h.between(6, 11).sum(), N))
print("theo giờ", ss.h.value_counts().sort_index().to_dict())
print("ngày đóng góp nhiều nhất cho khung 9h:", ss[ss.h == 9].d.value_counts().head(3).to_dict())

spike = ss.d.astype(str).isin(["2026-11-09", "2026-11-10"])
x = ss[~spike]
print("bỏ 09–10/11 (", spike.sum(), "phiên ): T2+T3", pct(x.dow.isin([0, 1]).sum(), len(x)),
      "· T7+CN", pct(x.dow.isin([5, 6]).sum(), len(x)),
      "· 06:00–11:59", pct(x.h.between(6, 11).sum(), len(x)))

print("phiên theo tuần", {str(k): v for k, v in ss.groupby("wk").size().items()})
pw = ss.groupby(["ma_hv", "wk"]).d.nunique()
print("người-tuần có vào app:", len(pw), "· chỉ 1 ngày", pct((pw == 1).sum(), len(pw)), "· trung vị", pw.median())

ss = ss.merge(l[["ma_hv", "nhom"]], on="ma_hv")
for g, gx in ss.groupby("nhom"):
    p = gx.groupby(["ma_hv", "wk"]).d.nunique()
    print(f"  {g}: {len(gx)} phiên, {gx.ma_hv.nunique()} người, 1 ngày/tuần {pct((p == 1).sum(), len(p))}")

# --- 04: video_opened, độ trễ so với ngày nội dung bắt đầu có người mở --------
v = rd("04_video_events.csv", parse_dates=["thoi_diem_vn"])
o = v[(v.su_kien == "video_opened") & ~v.ma_hv.isin(bad)].merge(l[["ma_hv", "nhom"]], on="ma_hv")
o["d"] = o.thoi_diem_vn.dt.normalize()


def tre(df):
    df = df.copy()
    df["lag"] = (df.d - df.groupby("ngay_hoc").d.transform("min")).dt.days
    first = df.sort_values("thoi_diem_vn").drop_duplicates(["ma_hv", "ngay_hoc"])
    q = df.lag.quantile([0.25, 0.5, 0.75]).to_dict()
    return (f"dòng={len(df)} p25/p50/p75={q[0.25]:.0f}/{q[0.5]:.0f}/{q[0.75]:.0f} ngày, "
            f">14 ngày {(df.lag > 14).mean() * 100:.1f}% | lần mở đầu mỗi người-bài: n={len(first)}, "
            f"trung vị {first.lag.median():.0f}, >14 ngày {(first.lag > 14).mean() * 100:.1f}%")


print("\n== 04 video_opened (sau lọc)")
print("TRỘN mọi khoá:", tre(o))
for g, gx in o.groupby("nhom"):
    print(f"  {g} ({gx.ma_hv.nunique()} người, {gx.ngay_hoc.nunique()} ngay_hoc, "
          f"{gx.thoi_diem_vn.min().date()}→{gx.thoi_diem_vn.max().date()}):", tre(gx))

ai = o[o.nhom == "AI20K (khoa trống)"].copy()
ai["dd"] = ai.thoi_diem_vn.dt.date
print("AI20K: ngày đầu có người mở từng ngay_hoc",
      {k: str(v) for k, v in ai.groupby("ngay_hoc").dd.min().items()})
print("AI20K: ngày đỉnh và % lượt mở rơi vào ngày đỉnh")
for k, gx in ai.groupby("ngay_hoc"):
    vc = gx.dd.value_counts()
    print(f"  ngay_hoc {k}: n={len(gx)}, đỉnh {vc.index[0]} ({vc.iloc[0] / len(gx) * 100:.1f}%)")
