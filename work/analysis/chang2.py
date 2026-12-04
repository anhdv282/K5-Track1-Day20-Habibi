"""Chặng 2 · tính mọi con số cho work/2-metrics-dashboard.md và dựng dashboard.

Chạy từ gốc repo:   python work/analysis/chang2.py
Cần: pandas, matplotlib. Chỉ ĐỌC data/. Ghi ra:
  - work/analysis/chang2_output.txt     (toàn bộ số in ra, để bảo vệ)
  - work/analysis/kiem_tay_10cap.md     (10 cặp người × video để kiểm tay; file 04 không có chữ người học)
  - work/dashboard/dashboard.png, work/dashboard/dashboard.html (chỉ bảng tổng hợp)

Luật viết bằng chữ ở work/2-metrics-dashboard.md, mục "Luật". Mỗi hàm dưới đây ghi số luật tương ứng (L1, L2…).
"""
import io
import sys
from contextlib import redirect_stdout

import numpy as np
import pandas as pd

D = "data/"
OUT_TXT = "work/analysis/chang2_output.txt"
OUT_CHECK = "work/analysis/kiem_tay_10cap.md"
OUT_PNG = "work/dashboard/dashboard.png"
OUT_HTML = "work/dashboard/dashboard.html"

START = pd.Timestamp("2026-10-06")  # L2: ngày mọi file chính (02, 04, 05) đều đã ghi; 06 từ 07/10
SO_LAUNCH = pd.Timestamp("2026-11-17")  # Sổ hiểu bài ra mắt
END = pd.Timestamp("2026-11-30 23:59:59")
LAST_FULL_WEEK = pd.Period("2026-11-23", "W-SUN")  # tuần 30/11 chỉ có 1 ngày -> không dùng làm kỳ đo
AUTO_PREFIX = ("giải thích giúp mình đoạn này trong bài giảng", "vì sao mình chọn sai câu này")
ASKING_BACK = ("Ducky Hay Hỏi", "Naveen Thinking")
SEED = 20


def rd(f, **k):
    return pd.read_csv(D + f, encoding="utf-8-sig", **k)


def pct(a, b, nd=1):
    return f"{a}/{b} = {a / b * 100:.{nd}f}%" if b else f"{a}/0"


def wk(t):
    return t.dt.to_period("W-SUN")  # tuần T2–CN


# ----------------------------------------------------------------------------- load
l = rd("01_learners.csv")
l["nhom_lop"] = l.nhom_lop.fillna("(không ghi)")
s02 = rd("02_app_sessions.csv", parse_dates=["thoi_diem_vn"])
vid = rd("03_videos.csv")
v04 = rd("04_video_events.csv", parse_dates=["thoi_diem_vn"])
c05 = rd("05_tutor_chat.csv", parse_dates=["thoi_diem_vn"])
m06 = rd("06_ai_classmate_messages.csv", parse_dates=["thoi_diem_vn"])
n07 = rd("07_notebook_entries.csv", parse_dates=["tao_luc_vn", "cap_nhat_luc_vn"])
e08 = rd("08_notebook_events.csv", parse_dates=["thoi_diem_vn"])

txt = c05.cau_hoc_vien_viet.fillna("").str.strip().str.lower()
c05["auto"] = txt.str.startswith(AUTO_PREFIX)  # L9: câu do app tự điền khi bấm nút
dur = vid.set_index("video").do_dai_giay

# Bảng dấu vết chung: một dòng = (ma_hv, thời điểm, file, có phải hoạt động học không)
seg_nonempty = v04.cac_doan_da_xem.notna() & (v04.su_kien == "video_segments_flushed")
# L12 (N5-B) · "hoạt động học" = CHỈ các dòng sau:
#   04 video_segments_flushed có cac_doan_da_xem khác rỗng (có đoạn mới được phát)
#   05 tin người học tự viết (question / reply / mention), BỎ 2 mẫu câu tự điền khi bấm nút
#   07 một bản viết trong Sổ (tao_luc_vn) · 08 so_hieu_bai_reviewed (viết xong và được Snoop nhận xét)
# KHÔNG tính: 02 (session_started, view_opened…), 04 video_opened / seeked / ended / flush rỗng,
#   05 tin tự điền, 06 (mọi lời AI tự hiện), 08 opened / closed / nghe_lai / on_tap_shown / on_tap_clicked / bang_the_*.
SO_HOC = ("so_hieu_bai_reviewed",)
cols4 = ["ma_hv", "thoi_diem_vn", "f", "hoc", "ev"]
traces = pd.concat([
    s02.assign(f="02", hoc=False, ev="02." + s02.su_kien)[cols4],
    v04.assign(f="04", hoc=seg_nonempty, ev="04." + v04.su_kien)[cols4],
    c05.assign(f="05", hoc=~c05.auto, ev=np.where(c05.auto, "05.tin tự điền", "05.tin tự viết"))[cols4],
    m06.assign(f="06", hoc=False, ev="06.lời AI")[cols4],
    e08.assign(f="08", hoc=e08.su_kien.isin(SO_HOC), ev="08." + e08.su_kien)[cols4],
    n07.rename(columns={"tao_luc_vn": "thoi_diem_vn"}).assign(f="07", hoc=True, ev="07.bản viết")[cols4],
], ignore_index=True)
# luật cũ của bản nháp (mọi tin 05, mọi sự kiện 08) — chỉ để in "số đổi bao nhiêu"
traces["hoc_old"] = traces.hoc | traces.f.isin(["05", "08"])


# ----------------------------------------------------------------------------- segments
def parse(sv):
    out = []
    for p in str(sv).split(";"):
        if "-" in p:
            a, b = p.split("-", 1)
            try:
                out.append((float(a), float(b)))
            except ValueError:
                pass
    return out


def union_len(segs, d):
    segs = sorted((max(0.0, a), min(d, b)) for a, b in segs if b > a)
    tot, cur_a, cur_b = 0.0, None, None
    for a, b in segs:
        if b <= a:
            continue
        if cur_b is None or a > cur_b:
            if cur_b is not None:
                tot += cur_b - cur_a
            cur_a, cur_b = a, b
        else:
            cur_b = max(cur_b, b)
    if cur_b is not None:
        tot += cur_b - cur_a
    return tot


def pair_table(v):
    """L5/L6: một dòng = cặp người × video có video_opened. Tính độ phủ hợp đoạn, cộng thẳng, ended, thời điểm đạt 90%."""
    v = v.sort_values("thoi_diem_vn")
    opened = v[v.su_kien == "video_opened"].groupby(["ma_hv", "video"]).agg(
        n_open=("su_kien", "size"), t_open=("thoi_diem_vn", "min"))
    fl = v[seg_nonempty.reindex(v.index, fill_value=False)]
    rows = []
    for (h, vd), g in fl.groupby(["ma_hv", "video"]):
        d = dur.get(vd, np.nan)
        segs, t90, t50 = [], pd.NaT, pd.NaT
        naive = 0.0
        for t, sv in zip(g.thoi_diem_vn, g.cac_doan_da_xem):
            ps = parse(sv)
            naive += sum(b - a for a, b in ps if b > a)
            segs += ps
            if pd.notna(d) and (pd.isna(t90) or pd.isna(t50)):
                cv = union_len(segs, d) / d
                if pd.isna(t50) and cv >= 0.5:
                    t50 = t
                if pd.isna(t90) and cv >= 0.9:
                    t90 = t
        cov = union_len(segs, d) / d if pd.notna(d) else np.nan
        rows.append((h, vd, cov, naive / d if pd.notna(d) else np.nan, t90, t50, segs))
    cov = pd.DataFrame(rows, columns=["ma_hv", "video", "cov", "naive", "t90", "t50", "segs"]).set_index(["ma_hv", "video"])
    ended = v[v.su_kien == "video_ended"].groupby(["ma_hv", "video"]).size().rename("n_ended")
    seeks = v[v.su_kien == "video_seeked"].copy()
    seeks["d"] = seeks.video.map(dur)
    seeks["to_end"] = seeks.tua_den_giay >= 0.95 * seeks.d
    se = seeks.groupby(["ma_hv", "video"]).agg(n_seek=("su_kien", "size"), seek_end=("to_end", "sum"))
    p = opened.join(cov, how="left").join(ended, how="left").join(se, how="left").reset_index()
    p[["n_ended", "n_seek", "seek_end"]] = p[["n_ended", "n_seek", "seek_end"]].fillna(0)
    p["cov"] = p["cov"].fillna(0).where(p.video.map(dur).notna())
    p["naive"] = p["naive"].fillna(0).where(p.video.map(dur).notna())
    p["dur"] = p.video.map(dur)
    p["ngay_hoc"] = p.video.map(vid.set_index("video").ngay_hoc)
    return p


# ----------------------------------------------------------------------------- filters (L1, N1)
def qa_like(v, c):
    """L1b: tài khoản giống QA/UAT = có ÍT NHẤT MỘT ngày với ≥500 dấu vết video VÀ ≥200 lần tua,
    VÀ ≥90% tin chat (≥20 tin) là câu tự điền. Ngưỡng 200 tua/ngày ≈ 5 lần p99 người-ngày (40)."""
    x = v.assign(d=v.thoi_diem_vn.dt.date)
    ud = x.groupby(["ma_hv", "d"]).agg(n=("su_kien", "size"), seek=("su_kien", lambda s: (s == "video_seeked").sum()))
    heavy = set(ud[(ud.n >= 500) & (ud.seek >= 200)].reset_index().ma_hv)
    cu = c.groupby("ma_hv").agg(n=("auto", "size"), auto=("auto", "sum"))
    autoish = set(cu[(cu.n >= 20) & (cu.auto / cu.n >= 0.9)].index)
    p99 = ud.seek.quantile(0.99)
    return heavy & autoish, heavy, autoish, p99, ud


def main():
    print("=" * 78, "\nCHẶNG 2 · số liệu (sinh bởi work/analysis/chang2.py)\n" + "=" * 78)

    # ---------------- Bước 2 · làm sạch
    print("\n## B2 · Tài khoản và dấu vết")
    any_trace = set(traces.ma_hv)
    l["co_dau_vet"] = l.ma_hv.isin(any_trace)
    print("Tổng tài khoản (01):", len(l), "· có ≥1 dấu vết ở bất kỳ file 02/04/05/06/07/08:", pct(l.co_dau_vet.sum(), len(l)))
    g = l.groupby("nhom_lop").agg(tk=("ma_hv", "size"), co_dau_vet=("co_dau_vet", "sum"))
    print(g.to_string())
    dev = set(l.loc[l.nhom_lop == "dev", "ma_hv"])
    lab = set(l.loc[l.nhom_lop == "labcoach-k3", "ma_hv"])
    kg = set(l.loc[l.nhom_lop == "(không ghi)", "ma_hv"])
    print("dev: màn hình đã mở (02 view_opened):", s02[s02.ma_hv.isin(dev)].man_hinh.value_counts().to_dict())
    print("labcoach-k3: số dấu vết =", traces.ma_hv.isin(lab).sum())
    print("(không ghi): ngày tạo:", l[l.ma_hv.isin(kg)].ngay_tao_tai_khoan.value_counts().to_dict())
    kga = l[l.ma_hv.isin(kg) & l.co_dau_vet]
    tr_kg = traces[traces.ma_hv.isin(kga.ma_hv)]
    print("(không ghi) có dấu vết:", len(kga), "người, dấu vết theo file:", tr_kg.f.value_counts().to_dict())
    print("  từng người (mã, ngày tạo, số dấu vết, khoảng ngày):")
    for h, gg in tr_kg.groupby("ma_hv"):
        print(f"   {h} tạo {kga.set_index('ma_hv').ngay_tao_tai_khoan[h]} · {len(gg)} dấu vết · "
              f"{gg.thoi_diem_vn.min():%d/%m}→{gg.thoi_diem_vn.max():%d/%m} · màn: "
              f"{s02[s02.ma_hv == h].man_hinh.dropna().value_counts().to_dict()} · chat {int((c05.ma_hv == h).sum())}")
    qa, heavy, autoish, p99, ud = qa_like(v04, c05)
    print(f"L1b QA-like: ngày nặng (≥500 dấu vết & ≥200 tua) = {sorted(heavy)} · chat ≥90% tự điền (≥20 tin) = {sorted(autoish)}")
    print(f"   p99 số lần tua của một người-ngày = {p99:.0f}; 5 người-ngày tua nhiều nhất:")
    print(ud.sort_values("seek", ascending=False).head(5).to_string())
    print("   => lọc theo hành vi:", sorted(qa))

    FA = dev | lab
    FB = FA | kg | qa
    return_vals = dict(FA=FA, FB=FB, qa=qa, kg=kg)
    return return_vals


def active_sets(excl):
    t = traces[~traces.ma_hv.isin(excl)]
    A = set(t.ma_hv)  # N2-A: bất kỳ file, toàn bộ data
    B = set(t[t.thoi_diem_vn >= START].ma_hv)  # N2-B: từ 06/10
    sess = s02[(s02.su_kien == "session_started") & ~s02.ma_hv.isin(excl)]
    B2 = set(sess[sess.thoi_diem_vn >= START].ma_hv) & B  # N2-B2: bắt buộc có phiên
    return A, B, B2


def metrics_core(excl, pairs_all, label):
    """Các số chính dùng để so phương án lọc (N1) và hoạt động (N2)."""
    A, B, B2 = active_sets(excl)
    p = pairs_all[pairs_all.ma_hv.isin(B) & pairs_all.dur.notna() & (pairs_all.t_open >= START)]
    comp = (p["cov"] >= 0.9)
    users_comp = p[comp].ma_hv.nunique()
    c = c05[c05.ma_hv.isin(B) & (c05.thoi_diem_vn >= START)]
    ai_any = c.ma_hv.nunique()
    ai_self = c[~c.auto].ma_hv.nunique()
    return dict(label=label, active=len(B), pairs=len(p), pair_comp=comp.sum(),
                pct_pair=comp.mean() * 100, users_comp=users_comp, pct_user_comp=users_comp / len(B) * 100,
                ai_any=ai_any, pct_ai_any=ai_any / len(B) * 100, ai_self=ai_self, pct_ai_self=ai_self / len(B) * 100)


def run():
    buf = io.StringIO()
    with redirect_stdout(buf):
        R = main()
        FA, FB, qa, kg = R["FA"], R["FB"], R["qa"], R["kg"]
        pairs_all = pair_table(v04)

        # ---------------- N1
        print("\n## N1 · Lọc tài khoản (số chính tính với N2-B: dấu vết từ 06/10; xem hết = hợp đoạn ≥90%)")
        rows = [metrics_core(FA, pairs_all, "N1-A: bỏ dev + labcoach-k3"),
                metrics_core(FA | kg, pairs_all, "N1-A + bỏ (không ghi)"),
                metrics_core(FA | qa, pairs_all, "N1-A + bỏ QA-like"),
                metrics_core(FB, pairs_all, "N1-B: A + (không ghi) + QA-like")]
        n1 = pd.DataFrame(rows).set_index("label")
        print(n1.round(1).to_string())
        print("Số tài khoản bị loại: N1-A", len(FA), "· N1-B", len(FB))

        EX = FB  # nhóm đã chốt N1-B
        A, B, B2 = active_sets(EX)

        # ---------------- N2
        print("\n## N2 · Ai là người hoạt động (sau lọc N1-B)")
        print("N2-A bất kỳ file, toàn bộ data (16/09→30/11):", len(A))
        print("N2-B có dấu vết từ 06/10:", len(B), "· N2-B2 thêm điều kiện phải có session_started từ 06/10:", len(B2))
        t = traces[traces.ma_hv.isin(B) & (traces.thoi_diem_vn >= START)]
        has_sess = set(s02[s02.su_kien == "session_started"].ma_hv)
        chat_users = set(c05[c05.thoi_diem_vn >= START].ma_hv) & B
        print("Người có chat từ 06/10 nhưng KHÔNG có phiên nào trong 02:", len(chat_users - has_sess), "/", len(chat_users))
        print("Người N2-B không có phiên nào trong 02:", len(B - has_sess), "· dấu vết theo file của họ:",
              t[t.ma_hv.isin(B - has_sess)].f.value_counts().to_dict())
        only_before = A - B
        print("Chỉ hoạt động trước 06/10 (rơi khỏi B):", len(only_before), "· dấu vết theo file:",
              traces[traces.ma_hv.isin(only_before)].f.value_counts().to_dict())
        # L9: % dùng AI = có ≥1 tin TỰ VIẾT; khoảng chat = khoảng của mẫu số (A: toàn kỳ, B/B2: từ 06/10)
        for nm, S, t0 in [("N2-A", A, pd.Timestamp("2000-01-01")), ("N2-B", B, START), ("N2-B2", B2, START)]:
            cc = c05[c05.ma_hv.isin(S) & (c05.thoi_diem_vn >= t0)]
            print(f"  % dùng AI · mẫu số {nm}, chat cùng khoảng: tự viết {pct(cc[~cc.auto].ma_hv.nunique(), len(S))} · "
                  f"tính cả tin bấm nút {pct(cc.ma_hv.nunique(), len(S))}")
        cc = c05[c05.ma_hv.isin(B)]
        print("  [soát lỗi bản nháp] mẫu số N2-B nhưng lấy chat TOÀN KỲ (lệch khoảng):",
              f"tự viết {pct(cc[~cc.auto].ma_hv.nunique(), len(B))} · cả bấm nút {pct(cc.ma_hv.nunique(), len(B))}",
              "· số người N2-B chỉ có tin tự viết trước 06/10:",
              len(set(cc[~cc.auto].ma_hv) - set(cc[~cc.auto & (cc.thoi_diem_vn >= START)].ma_hv)))

        # ---------------- N3
        print("\n## N3 · Xem hết (người hoạt động N2-B, video_opened từ 06/10)")
        P = pairs_all[pairs_all.ma_hv.isin(B) & (pairs_all.t_open >= START)].copy()
        print("Cặp người×video có video_opened:", len(P), "· trong đó video không có độ dài:", P.dur.isna().sum(),
              "cặp (", P[P.dur.isna()].video.nunique(), "video) -> loại khỏi mẫu số")
        opens = v04[(v04.su_kien == "video_opened") & v04.ma_hv.isin(B) & (v04.thoi_diem_vn >= START)]
        print("Lượt mở:", len(opens), "· lượt mở / cặp: TB", round(P.n_open.mean(), 2), "· trung vị", P.n_open.median(), "· max", int(P.n_open.max()))
        Pd = P[P.dur.notna()].copy()
        # cho chang3_dist.py: chỉ mã người, mã video, độ phủ (không có chữ người học)
        import os; os.makedirs("work/analysis/tmp", exist_ok=True)
        Pd[["ma_hv", "video", "cov"]].to_csv("work/analysis/tmp/pairs_cov.csv", index=False)
        pd.Series(sorted(B), name="ma_hv").to_csv("work/analysis/tmp/active_B.csv", index=False)
        n = len(Pd)
        print("Mẫu số cặp có độ dài:", n)
        Pn = P[P.dur.isna()]
        print("L6b · 6 video thiếu do_dai_giay trong 03:", sorted(vid[vid.do_dai_giay.isna()].video),
              "· cặp bị ảnh hưởng (người N2-B, mở từ 06/10):", len(Pn), "cặp,", Pn.ma_hv.nunique(), "người",
              "· trong đó có video_ended:", int((Pn.n_ended > 0).sum()))
        c90 = int((Pd["cov"] >= 0.9).sum())
        print("   cách xử lý → % cặp xem hết: (1) loại khỏi mẫu số [chọn]:", pct(c90, n),
              "· (2) giữ trong mẫu số, coi là chưa xem hết:", pct(c90, n + len(Pn)),
              "· (3) giữ, dùng video_ended cho riêng các cặp đó:", pct(c90 + int((Pn.n_ended > 0).sum()), n + len(Pn)))
        print("N3-A video_ended (≥1 lần) :", pct(int((Pd.n_ended > 0).sum()), n))
        for th in (0.8, 0.9, 0.95):
            print(f"N3-B hợp đoạn ≥{int(th * 100)}%       :", pct(int((Pd["cov"] >= th).sum()), n))
        print("Bẫy 1 · cộng thẳng đoạn (không gộp) >100%:", pct(int((Pd.naive > 1.0).sum()), n),
              "· cộng thẳng ≥90%:", pct(int((Pd.naive >= 0.9).sum()), n))
        trap2 = Pd[(Pd.n_ended > 0) & (Pd["cov"] < 0.5)]
        print("Bẫy 2 · có video_ended nhưng hợp đoạn <50%:", len(trap2), "cặp · trong đó có tua vào 5% cuối:",
              int((trap2.seek_end > 0).sum()))
        sk = v04[(v04.su_kien == "video_seeked") & v04.ma_hv.isin(B)].copy()
        sk["d"] = sk.video.map(dur)
        print("Số lần tua vào 5% cuối video (người N2-B, toàn kỳ):", int((sk.tua_den_giay >= 0.95 * sk.d).sum()))
        Rw = pairs_all[pairs_all.dur.notna()]
        Rs = Rw[Rw.naive > 0]
        print("Đối chiếu số dò sơ (TOÀN BỘ data, chưa lọc): cộng thẳng >100%:", pct(int((Rw.naive > 1).sum()), len(Rw)),
              "· trên cặp có ≥1 đoạn:", pct(int((Rs.naive > 1).sum()), len(Rs)),
              "· ended mà hợp đoạn <50%:", int(((Rw.n_ended > 0) & (Rw["cov"] < 0.5)).sum()),
              "· tua vào 5% cuối:", int(Rw.seek_end.sum()))
        print("Trên cặp có ≥1 đoạn (người N2-B): cộng thẳng >100%:", pct(int((Pd[Pd.naive > 0].naive > 1).sum()), int((Pd.naive > 0).sum())))
        print("Ma trận ended × hợp đoạn≥90%:")
        print(pd.crosstab(Pd.n_ended > 0, Pd["cov"] >= 0.9, rownames=["ended"], colnames=["cov>=90%"]).to_string())
        # Đơn vị: mỗi lượt mở
        o = opens.copy()
        o["dur"] = o.video.map(dur)
        o = o[o.dur.notna()]
        # gán độ phủ theo lượt mở: các flush của cặp đó từ lúc mở tới lần mở kế tiếp
        vv = v04[v04.ma_hv.isin(B)].sort_values("thoi_diem_vn").copy()
        vv["open_id"] = (vv.su_kien == "video_opened").groupby([vv.ma_hv, vv.video]).cumsum()
        fl = vv[(vv.su_kien == "video_segments_flushed") & vv.cac_doan_da_xem.notna() & (vv.open_id > 0)]
        per_open = fl.groupby(["ma_hv", "video", "open_id"]).cac_doan_da_xem.apply(lambda s: sum((parse(x) for x in s), []))
        oo = vv[(vv.su_kien == "video_opened") & (vv.thoi_diem_vn >= START)].set_index(["ma_hv", "video", "open_id"])
        oo = oo[oo.index.get_level_values(1).map(lambda x: pd.notna(dur.get(x)))]
        cov_open = [union_len(per_open.get(i, []), dur[i[1]]) / dur[i[1]] for i in oo.index]
        cov_open = pd.Series(cov_open, index=oo.index)
        print("Đơn vị = mỗi lượt mở: hợp đoạn ≥90% trong lượt đó:", pct(int((cov_open >= 0.9).sum()), len(cov_open)),
              "· lượt mở không phát giây nào:", pct(int((cov_open == 0).sum()), len(cov_open)))
        # Người
        u90 = Pd[Pd["cov"] >= 0.9].ma_hv.nunique()
        uend = Pd[Pd.n_ended > 0].ma_hv.nunique()
        nu = Pd.ma_hv.nunique()
        print("Theo người (mẫu số = người N2-B có mở ≥1 video có độ dài):", nu, "· có ≥1 video hợp đoạn ≥90%:", pct(u90, nu),
              "· có ≥1 video_ended:", pct(uend, nu), "· mẫu số = mọi người N2-B:", pct(u90, len(B)))

        # ---------------- N4
        print("\n## N4 · Ai dùng Sổ hiểu bài")
        all_acc = set(l.ma_hv) - EX
        act_since = set(traces[(traces.thoi_diem_vn >= SO_LAUNCH) & traces.ma_hv.isin(B)].ma_hv)
        opened_so = set(e08[e08.su_kien == "so_hieu_bai_opened"].ma_hv) - EX
        # L13: "bản viết" = che_do = viet (khớp Core Action Card Sổ và WPL); bỏ ôn tập (on_tap) và nháp không có che_do
        rv_viet = e08[(e08.su_kien == "so_hieu_bai_reviewed") & (e08.che_do == "viet")]
        wrote = (set(n07[n07.che_do == "viet"].ma_hv) | set(rv_viet.ma_hv)) - EX
        wrote_old = (set(n07.ma_hv) | set(e08[e08.su_kien == "so_hieu_bai_reviewed"].ma_hv)) - EX
        rewrote = (set(n07[n07.so_lan_nho_nhan_xet > 1].ma_hv) | set(e08[e08.lan_nho_nhan_xet > 1].ma_hv)) - EX
        print("Mẫu số: tài khoản sau lọc", len(all_acc), "· người hoạt động N2-B", len(B), "· người hoạt động từ 17/11", len(act_since))
        print("  tài khoản sau lọc KHÔNG có dấu vết nào · toàn kỳ (16/09–30/11):", pct(len(all_acc - A), len(all_acc)),
              "· từ 06/10 (06/10–30/11):", pct(len(all_acc - B), len(all_acc)))
        print("  [luật cũ] viết = mọi dòng 07 hoặc mọi reviewed:", len(wrote_old), "người · /hoạt động từ 17/11",
              pct(len(wrote_old & act_since), len(act_since)), "· luật mới (che_do = viet):", len(wrote))
        for nm, S in [("mở tab", opened_so), ("viết ≥1 ý (07 hoặc reviewed, che_do = viet)", wrote), ("viết lại sau nhận xét", rewrote)]:
            print(f"  {nm}: {len(S)} người · /tài khoản {pct(len(S & all_acc), len(all_acc))} · /hoạt động {pct(len(S & B), len(B))} · /hoạt động từ 17/11 {pct(len(S & act_since), len(act_since))}")
        print("  viết / mở:", pct(len(wrote & opened_so), len(opened_so)))
        print("  07: số ý", len(n07[~n07.ma_hv.isin(EX)]), "· che_do", n07[~n07.ma_hv.isin(EX)].che_do.value_counts().to_dict(),
              "· so_lan_nho_nhan_xet>1:", int((n07[~n07.ma_hv.isin(EX)].so_lan_nho_nhan_xet > 1).sum()))

        # ---------------- N5
        print("\n## N5 · Thế nào là quay lại (nhịp tuần)")
        f04 = v04[v04.su_kien == "video_segments_flushed"]
        print("04 · ly_do_ghi của video_segments_flushed:", f04.ly_do_ghi.value_counts().to_dict(),
              "· hidden =", pct(int((f04.ly_do_ghi == "hidden").sum()), len(f04)),
              "· dòng có cac_doan_da_xem rỗng =", pct(int(f04.cac_doan_da_xem.isna().sum()), len(f04)))
        hid = f04[f04.ly_do_ghi == "hidden"]
        print("   trong các dòng hidden, rỗng (không có đoạn mới):", pct(int(hid.cac_doan_da_xem.isna().sum()), len(hid)))
        tb = traces[traces.ma_hv.isin(B) & (traces.thoi_diem_vn >= START)].copy()
        tb["d"] = tb.thoi_diem_vn.dt.date
        evt = tb.groupby("ev").agg(dong=("hoc", "size"), tinh_la_hoc=("hoc", "sum"))
        print("L12 · bảng sự kiện (người N2-B, từ 06/10) · dòng / số dòng được tính là hoạt động học:")
        print(evt.sort_values("dong", ascending=False).to_string())
        ud_all = tb.groupby(["ma_hv", "d"]).hoc.any()
        print("Người-ngày có dấu vết:", len(ud_all), "· KHÔNG có hoạt động học (chỉ phiên/màn hình/flush rỗng/lời AI hiện):",
              pct(int((~ud_all).sum()), len(ud_all)))
        ss = s02[(s02.su_kien == "session_started") & s02.ma_hv.isin(B)].copy()
        ss["wk"] = wk(ss.thoi_diem_vn)
        ss["d"] = ss.thoi_diem_vn.dt.date
        pw = ss.groupby(["ma_hv", "wk"]).agg(phien=("d", "size"), ngay=("d", "nunique"))
        print("Người-tuần có phiên:", len(pw), "· phiên/tuần TB", round(pw.phien.mean(), 2), "max", int(pw.phien.max()),
              "· ngày/tuần TB", round(pw.ngay.mean(), 2), "· người-tuần có ≥2 phiên nhưng chỉ 1 ngày:",
              pct(int(((pw.phien >= 2) & (pw.ngay == 1)).sum()), len(pw)))

        # cohort
        first = traces[~traces.ma_hv.isin(EX)].groupby("ma_hv").thoi_diem_vn.min()
        coh = first[first >= START].rename("t0").to_frame()
        coh["cw"] = wk(coh.t0)
        coh = coh[coh.cw <= LAST_FULL_WEEK]
        print("Cohort (tuần T2–CN của dấu vết ĐẦU TIÊN ở mọi file; chỉ người có dấu vết đầu từ 06/10):", len(coh), "người;",
              "bỏ", int((first < START).sum()), "người có dấu vết đầu trước 06/10")
        print("   Ngày tạo tài khoản ≠ ngày bắt đầu: người tạo 05/11 có dấu vết đầu tiên",
              coh[coh.index.isin(l[l.ngay_tao_tai_khoan == "2026-11-05"].ma_hv)].t0.dt.date.value_counts().sort_index().head(8).to_dict())

        learn = tb[tb.hoc].copy()
        learn["wk"] = wk(learn.thoi_diem_vn)
        sesswk = ss[["ma_hv", "wk"]].drop_duplicates()
        learnwk = learn[["ma_hv", "wk"]].drop_duplicates()
        anywk = tb.assign(wk=wk(tb.thoi_diem_vn))[["ma_hv", "wk"]].drop_duplicates()

        def cohort_table(actwk, name):
            a = actwk.merge(coh.reset_index()[["ma_hv", "cw"]], on="ma_hv")
            a["k"] = (a.wk - a.cw).apply(lambda x: x.n)
            a = a[(a.k >= 0) & (a.wk <= LAST_FULL_WEEK)]
            size = coh.groupby("cw").size()
            tab = a.groupby(["cw", "k"]).ma_hv.nunique().unstack(fill_value=0)
            tab = tab.reindex(size.index, fill_value=0)
            # kỳ chưa quan sát được -> NaN
            for cw in tab.index:
                for k in tab.columns:
                    if cw + k > LAST_FULL_WEEK:
                        tab.loc[cw, k] = np.nan
            tab.insert(0, "co_cohort", size)
            pc = tab.drop(columns="co_cohort").div(size, axis=0) * 100
            print(f"\nCohort · quay lại = {name} · SỐ TUYỆT ĐỐI (cột k = tuần thứ k sau tuần đầu)")
            print(tab.to_string())
            print(f"Cohort · quay lại = {name} · % trên cỡ cohort")
            print(pc.round(1).to_string())
            # gộp có trọng số
            w = {}
            for k in (1, 2, 3):
                ok = tab[k].notna() if k in tab.columns else pd.Series(False, index=tab.index)
                if ok.any():
                    w[k] = (int(tab.loc[ok, k].sum()), int(size[ok].sum()))
            print("Gộp mọi cohort quan sát được:", {f"W{k}": pct(*w[k]) for k in w})
            return tab, pc, w

        tab_learn, pc_learn, w_learn = cohort_table(learnwk, "có hoạt động học (L12: đoạn video mới, tin tự viết, bản viết / reviewed trong Sổ)")
        oldwk = tb[tb.hoc_old].assign(wk=lambda x: wk(x.thoi_diem_vn))[["ma_hv", "wk"]].drop_duplicates()
        _, _, w_old = cohort_table(oldwk, "[luật cũ bản nháp: mọi tin 05 + mọi sự kiện 08]")
        tab_sess, pc_sess, w_sess = cohort_table(sesswk, "có session_started")
        tab_any, pc_any, w_any = cohort_table(anywk, "có dấu vết bất kỳ")

        # ---------------- metrics
        print("\n## B1 · Bộ metric")
        Pd["t90"] = pd.to_datetime(Pd.t90)
        # Activation (L3)
        act_t = Pd.dropna(subset=["t90"]).groupby("ma_hv").t90.min()
        cA = coh[coh.t0 <= pd.Timestamp("2026-11-23 23:59:59")].copy()  # đủ 7 ngày quan sát
        cA["t_act"] = cA.index.map(act_t)
        cA["act7"] = (cA.t_act - cA.t0) <= pd.Timedelta(days=7)
        print("M2 Activation D7: người mới (dấu vết đầu từ 06/10 tới 23/11) xem hết (hợp đoạn ≥90%) ≥1 video trong 7 ngày:",
              pct(int(cA.act7.sum()), len(cA)))
        print("   theo tuần cohort:", {str(k): pct(int(g.act7.sum()), len(g)) for k, g in cA.groupby("cw")})
        # Leading (L4) Day 0 ≥50%
        t50 = Pd.dropna(subset=["t50"]).copy()
        t50["t50"] = pd.to_datetime(t50.t50)
        first50 = t50.groupby("ma_hv").t50.min()
        coh["t50"] = coh.index.map(first50)
        coh["day0"] = coh.t50.dt.date == coh.t0.dt.date
        lw = learnwk.merge(coh.reset_index()[["ma_hv", "cw"]], on="ma_hv")
        lw["k"] = (lw.wk - lw.cw).apply(lambda x: x.n)
        w1 = set(lw[lw.k == 1].ma_hv)
        cc = coh[coh.cw + 1 <= LAST_FULL_WEEK].copy()
        cc["w1"] = cc.index.isin(w1)
        cc["act7"] = cc.index.map(cA.act7).fillna(False).astype(bool)
        print("M5 Chỉ báo sớm Day 0: người mới xem ≥50% (hợp đoạn) một video ngay trong ngày đầu:", pct(int(coh.day0.sum()), len(coh)))
        tw = act_t.dt.to_period("W-SUN")
        cc["act_w0"] = cc.index.map(lambda h: h in tw.index and tw[h] == cc.cw[h]).astype(bool)
        for col, nm in [("day0", "Day0 ≥50%"), ("act7", "Activation D7"), ("act_w0", "H1 · đạt ≥90% một video ngay trong tuần 0")]:
            yes, no = cc[cc[col]], cc[~cc[col]]
            print(f"   W1 (hoạt động học) | {nm}=có: {pct(int(yes.w1.sum()), len(yes))} · {nm}=không: {pct(int(no.w1.sum()), len(no))}")
        # Sổ -> W1? (chỉ cohort từ 17/11 tới 16/11? sổ ra 17/11) -> dùng người active tuần 16–22/11 có reviewed hay không, quay lại tuần 23–29/11
        rv = e08[(e08.su_kien == "so_hieu_bai_reviewed") & (e08.che_do == "viet") & ~e08.ma_hv.isin(EX)]  # L13
        wk47 = pd.Period("2026-11-16", "W-SUN")
        act47 = set(learnwk[learnwk.wk == wk47].ma_hv)
        act48 = set(learnwk[learnwk.wk == wk47 + 1].ma_hv)
        rv47 = set(rv[wk(rv.thoi_diem_vn) == wk47].ma_hv) & act47
        print("H3 · người hoạt động học tuần 16–22/11:", len(act47), "· có so_hieu_bai_reviewed (che_do = viet) tuần đó:", len(rv47))
        print("   quay lại tuần 23–29/11 | có viết sổ:", pct(len(rv47 & act48), len(rv47)),
              "· không viết sổ:", pct(len((act47 - rv47) & act48), len(act47 - rv47)))
        # so sánh công bằng hơn: chỉ người cũng xem hết ≥1 video tuần đó
        comp47 = set(Pd[(pd.to_datetime(Pd.t90).dt.to_period("W-SUN") == wk47)].ma_hv) & act47
        print("   chỉ xét người có xem hết ≥1 video tuần 16–22/11 (", len(comp47), "): viết sổ",
              pct(len(rv47 & comp47 & act48), len(rv47 & comp47)), "· không viết",
              pct(len((comp47 - rv47) & act48), len(comp47 - rv47)))

        # NSM (L7) Weekly Prepared Learners
        comp_wk = Pd.dropna(subset=["t90"]).assign(wk=lambda x: pd.to_datetime(x.t90).dt.to_period("W-SUN"))[["ma_hv", "wk"]]
        rv_wk = rv.assign(wk=wk(rv.thoi_diem_vn))[["ma_hv", "wk"]]
        prep = pd.concat([comp_wk, rv_wk]).drop_duplicates()
        prep = prep[prep.ma_hv.isin(B)]
        wau_learn = learnwk[learnwk.ma_hv.isin(B)].groupby("wk").ma_hv.nunique()
        wau_sess = sesswk[sesswk.ma_hv.isin(B)].groupby("wk").ma_hv.nunique()
        wpl = prep.groupby("wk").ma_hv.nunique()
        weekly = pd.DataFrame({"WAU_phien": wau_sess, "WAU_hoc": wau_learn, "WPL_NSM": wpl}).fillna(0).astype(int)
        weekly = weekly[(weekly.index >= wk(pd.Series([START])).iloc[0]) & (weekly.index <= LAST_FULL_WEEK)]
        weekly["WPL/WAU_hoc %"] = (weekly.WPL_NSM / weekly.WAU_hoc.replace(0, np.nan) * 100).round(1)
        newc = coh.groupby("cw").size()
        weekly["nguoi_moi"] = newc.reindex(weekly.index).fillna(0).astype(int)
        print("M1 North Star · Weekly Prepared Learners (WPL) và WAU theo tuần:")
        print(weekly.to_string())

        # Engagement (L8)
        ce = comp_wk[comp_wk.ma_hv.isin(B)].groupby(["ma_hv", "wk"]).size()
        lwk = learnwk[learnwk.ma_hv.isin(B) & (learnwk.wk <= LAST_FULL_WEEK)].set_index(["ma_hv", "wk"])
        lwk["n_comp"] = ce.reindex(lwk.index).fillna(0)
        # độ rộng: số tính năng có hoạt động học trong tuần
        feat = pd.concat([
            learn[learn.f == "04"].assign(ft="video"), learn[learn.f == "05"].assign(ft="ai"), learn[learn.f.isin(["07", "08"])].assign(ft="so")])
        nf = feat.groupby(["ma_hv", "wk"]).ft.nunique()
        lwk["n_feat"] = nf.reindex(lwk.index).fillna(0)
        print("M3 Engagement (người-tuần có hoạt động học, ≤ tuần 23–29/11):", len(lwk),
              "· số video xem hết / người-tuần: TB", round(lwk.n_comp.mean(), 2), "trung vị", lwk.n_comp.median(),
              "· người-tuần có ≥1 video xem hết:", pct(int((lwk.n_comp > 0).sum()), len(lwk)),
              "· dùng ≥2 tính năng:", pct(int((lwk.n_feat >= 2).sum()), len(lwk)))
        pre = lwk[lwk.index.get_level_values(1) < pd.Period("2026-11-16", "W-SUN")]
        post = lwk[lwk.index.get_level_values(1) >= pd.Period("2026-11-16", "W-SUN")]
        print("   trước 16/11: TB", round(pre.n_comp.mean(), 2), "· từ 16/11: TB", round(post.n_comp.mean(), 2))

        # Guardrail (L10): lần dừng trong 10 giây sau lời hỏi ngược của bạn học AI (KHÔNG khẳng định do AI)
        pz = v04[(v04.su_kien == "video_segments_flushed") & (v04.ly_do_ghi == "pause") & v04.cac_doan_da_xem.notna() & v04.ma_hv.isin(B)].copy()
        ab = m06[m06.agent.isin(ASKING_BACK) & m06.ma_hv.isin(B)]
        print("06 · vi_tri_trong_video_giay trống:", pct(int(m06.vi_tri_trong_video_giay.isna().sum()), len(m06)),
              "-> KHÔNG ghép theo vị trí được (thử ghép ±2 giây ra 0 khớp); ghép theo thời gian")
        pz = pz.sort_values("thoi_diem_vn")

        def near_ai(src, shift=pd.Timedelta(0), win=10):
            s_ = src.assign(t_ai=(src.thoi_diem_vn + shift).astype(pz.thoi_diem_vn.dtype))[["ma_hv", "t_ai"]].sort_values("t_ai")
            x = pd.merge_asof(pz, s_, left_on="thoi_diem_vn", right_on="t_ai", by="ma_hv",
                              direction="backward", tolerance=pd.Timedelta(seconds=win))
            return x.t_ai.notna().values

        pz["ai"] = near_ai(ab)
        placebo = near_ai(ab, pd.Timedelta(minutes=5))
        print("M6 Canh chừng · lần dừng trong 10 giây sau lời hỏi ngược (pause có đoạn mới, ≤10 giây sau một lời Ducky/Naveen):", pct(int(pz.ai.sum()), len(pz)),
              "· mốc giả (dời lời AI +5 phút):", pct(int(placebo.sum()), len(pz)),
              "· phần vượt mốc giả ≈", round((pz.ai.mean() - placebo.mean()) * 100, 1), "điểm %")
        for w_ in (5, 30):
            a_, b_ = near_ai(ab, win=w_), near_ai(ab, pd.Timedelta(minutes=5), win=w_)
            print(f"   cửa sổ {w_} giây: {pct(int(a_.sum()), len(pz))} · mốc giả {pct(int(b_.sum()), len(pz))} · vượt ≈ {(a_.mean() - b_.mean()) * 100:.1f} điểm %")
        pz["wk"] = wk(pz.thoi_diem_vn)
        print("   theo tuần:", {str(k): pct(int(g.ai.sum()), len(g)) for k, g in pz.groupby("wk") if k <= LAST_FULL_WEEK})
        # cặp có/không có pause do AI -> xem hết?
        pa = pz[pz.ai][["ma_hv", "video"]].drop_duplicates().assign(aip=True)
        Pg = Pd.merge(pa, on=["ma_hv", "video"], how="left").fillna({"aip": False})
        for k_, g_ in Pg.groupby("aip"):
            print(f"   cặp {'CÓ' if k_ else 'KHÔNG'} có lần dừng trong 10 giây sau lời hỏi ngược: xem hết ≥90% {pct(int((g_['cov'] >= 0.9).sum()), len(g_))}")
        rep = c05[c05.lan_hoi_thu_ve_cung_cau.notna() & c05.ma_hv.isin(B)]
        print("   Canh chừng phụ · tin có lan_hoi_thu_ve_cung_cau ≥1 (hỏi lại cùng câu):", pct(int((rep.lan_hoi_thu_ve_cung_cau >= 1).sum()), len(rep)))

        # AI reply rate (L11)
        shown = m06[m06.agent.isin(ASKING_BACK) & m06.ma_hv.isin(B) & m06.loi_ai_ma.notna()][["ma_hv", "loi_ai_ma"]].drop_duplicates()
        replied = c05[(c05.kieu == "reply") & c05.dang_tra_loi_loi_ai_ma.notna()][["ma_hv", "dang_tra_loi_loi_ai_ma"]].drop_duplicates()
        replied.columns = ["ma_hv", "loi_ai_ma"]
        hit = shown.merge(replied, on=["ma_hv", "loi_ai_ma"])
        print("M7 Trợ giảng AI · tỷ lệ đáp lại hỏi ngược: (người, lời Ducky/Naveen) được reply:", pct(len(hit), len(shown), 2),
              "· số người từng reply ≥1:", hit.ma_hv.nunique(), "/", shown.ma_hv.nunique(), "người từng thấy lời hỏi ngược")
        # H2: reply -> completion
        c_rep = c05[(c05.kieu == "reply") & c05.ma_hv.isin(B) & (c05.thoi_diem_vn >= START) & (c05.thoi_diem_vn <= END)]  # cùng kỳ với video
        print("   H2 · reply giới hạn 06/10–30/11 (cùng kỳ video):", len(c_rep), "tin ·", c_rep.ma_hv.nunique(), "người",
              "· [cũ, toàn kỳ]:", c05[(c05.kieu == "reply") & c05.ma_hv.isin(B)].ma_hv.nunique(), "người")
        rep_users = set(c_rep.ma_hv)
        Pd["rep_user"] = Pd.ma_hv.isin(rep_users)
        for k_, g_ in Pd.groupby("rep_user"):
            print(f"   H2 · cặp của người {'CÓ' if k_ else 'CHƯA'} từng reply AI: xem hết ≥90% {pct(int((g_['cov'] >= 0.9).sum()), len(g_))}")
        # cùng ngay_hoc
        rr = c_rep[["ma_hv", "ngay_hoc"]].drop_duplicates().assign(rnh=True)
        Pn = Pd.merge(rr, on=["ma_hv", "ngay_hoc"], how="left").fillna({"rnh": False})
        for k_, g_ in Pn[Pn.rep_user].groupby("rnh"):
            print(f"   H2 · trong người từng reply: cặp ở ngày học {'CÓ' if k_ else 'KHÔNG'} reply: xem hết {pct(int((g_['cov'] >= 0.9).sum()), len(g_))}")

        # % dùng AI (kiểm AI)
        cB = c05[c05.ma_hv.isin(B) & (c05.thoi_diem_vn >= START)]
        print("\n## Kiểm AI · % dùng trợ giảng AI (mẫu số người N2-B =", len(B), ", chat từ 06/10)")
        print("  tính cả tin bấm nút:", pct(cB.ma_hv.nunique(), len(B)))
        print("  chỉ tin tự viết (bỏ 2 mẫu câu tự điền):", pct(cB[~cB.auto].ma_hv.nunique(), len(B)))
        print("  chỉ có tin bấm nút (không tự viết câu nào):", cB.ma_hv.nunique() - cB[~cB.auto].ma_hv.nunique(), "người")
        print("  tin tự điền / tổng tin:", pct(int(cB.auto.sum()), len(cB)))
        print("  hỏi Snoop (kieu=question, tự viết):", pct(cB[(cB.kieu == "question") & ~cB.auto].ma_hv.nunique(), len(B)),
              "· reply bạn học AI:", pct(cB[cB.kieu == "reply"].ma_hv.nunique(), len(B)))
        print("  trên toàn bộ tài khoản sau lọc:", pct(cB[~cB.auto].ma_hv.nunique(), len(set(l.ma_hv) - EX)))

        # ---------------- check tay
        rng_pairs = Pd.sample(10, random_state=SEED)
        hard = pd.concat([
            Pd[(Pd.n_ended > 0) & (Pd["cov"] < 0.5)].sample(1, random_state=SEED).assign(loai="có video_ended nhưng hợp đoạn <50%"),
            Pd[(Pd.naive > 1.0) & (Pd["cov"] < 0.9)].sample(1, random_state=SEED).assign(loai="cộng thẳng >100% (nhưng hợp đoạn <90%)"),
            Pd[(Pd.n_ended == 0) & (Pd["cov"] >= 0.9)].sample(1, random_state=SEED).assign(loai="hợp đoạn ≥90% mà không có video_ended"),
        ])
        write_check(rng_pairs, hard)
        print("\n## Kiểm tay · 10 cặp (random_state =", SEED, ") ->", OUT_CHECK)
        print(rng_pairs[["ma_hv", "video", "dur", "n_open", "n_ended", "cov", "naive"]].round(3).to_string())
        print("Ca khó chọn có chủ đích (mỗi loại 1 cặp, random_state =", SEED, "):")
        print(hard[["loai", "ma_hv", "video", "dur", "n_open", "n_ended", "n_seek", "seek_end", "cov", "naive"]].round(3).to_string())

        extra_zero_play()
        agg = dict(n1=n1, weekly=weekly, pc_learn=pc_learn, tab_learn=tab_learn, pc_sess=pc_sess, w_learn=w_learn,
                   w_sess=w_sess, Pd=Pd, B=B, coh=coh, cA=cA, pz=pz, hit=hit, shown=shown, cB=cB,
                   act_since=act_since, wrote=wrote, opened_so=opened_so, rewrote=rewrote, lwk=lwk, EX=EX, act47=act47)
    out = buf.getvalue()
    open(OUT_TXT, "w").write(out)
    print(out)
    try:
        from chang2_dashboard import build
    except ImportError:
        print("(chưa có chang2_dashboard.py, bỏ qua dashboard)")
        return
    build(agg, c05, e08, n07, OUT_PNG, OUT_HTML)
    print("Đã ghi", OUT_PNG, OUT_HTML, OUT_TXT, OUT_CHECK)


def _trace_block(r, i, prefix):
    cols = ["thoi_diem_vn", "su_kien", "mo_tu_giay", "cac_doan_da_xem", "ly_do_ghi", "so_lan_dung", "so_lan_chuyen_tab",
            "toc_do_phat", "tua_tu_giay", "tua_den_giay", "tua_qua_cau_hoi"]
    x = v04[(v04.ma_hv == r.ma_hv) & (v04.video == r.video)].sort_values("thoi_diem_vn")[cols]
    return [f"## {prefix} {i} · {r.ma_hv} × {r.video} · độ dài {r.dur:.1f} giây · {len(x)} dòng", "",
            "```\n" + x.astype(object).where(x.notna(), "").to_string(index=False) + "\n```", ""]


def write_check(sample, hard):
    import os
    if os.path.exists(OUT_CHECK) and "… / 10" not in open(OUT_CHECK).read():
        print(f"(bỏ qua ghi {OUT_CHECK}: nhóm đã điền kết luận tay, không ghi đè)")
        return
    _write_check(sample, hard)


def _write_check(sample, hard):
    lines = ["# Kiểm tay 10 cặp người × video (Chặng 2, Bước 4)", "",
             f"Sinh bởi `work/analysis/chang2.py`, `random_state = {SEED}`, lấy từ các cặp của người hoạt động (N1-B, N2-B) có `video_opened` từ 06/10 và video có `do_dai_giay`.",
             "File 04 không có chữ người học. **Cột \"Kết luận tay\" để nhóm tự đọc dòng và điền**, đừng nhìn cột luật trước.", "",
             "| # | ma_hv | video | độ dài (giây) | Luật A: có video_ended | Luật B: hợp đoạn | B ≥90% | Cộng thẳng (bẫy) | Kết luận tay (xem hết? vì sao) | Khớp A? | Khớp B? |",
             "|---|---|---|---|---|---|---|---|---|---|---|"]
    for i, r in enumerate(sample.itertuples(), 1):
        lines.append(f"| {i} | {r.ma_hv} | {r.video} | {r.dur:.1f} | {'có' if r.n_ended > 0 else 'không'} | {r.cov * 100:.1f}% | "
                     f"{'xem hết' if r.cov >= 0.9 else 'chưa'} | {r.naive * 100:.1f}% |  |  |  |")
    lines += ["", "**Khớp luật A:** … / 10 · **Khớp luật B:** … / 10", "",
              "# Ca khó chọn có chủ đích", "",
              f"Không ngẫu nhiên: mỗi loại lấy 1 cặp trong nhóm cặp cùng loại (`random_state = {SEED}`), cùng tập người và cặp như trên. "
              "Mục đích là thử luật ở chỗ nó dễ sai nhất. **Cột \"Kết luận tay\" để nhóm điền.**", "",
              "| # | Loại ca khó | ma_hv | video | độ dài (giây) | Luật A: video_ended | Luật B: hợp đoạn | B ≥90% | Cộng thẳng | Số lần tua · tua vào 5% cuối | Kết luận tay | Khớp A? | Khớp B? |",
              "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for i, r in enumerate(hard.itertuples(), 1):
        lines.append(f"| K{i} | {r.loai} | {r.ma_hv} | {r.video} | {r.dur:.1f} | {'có' if r.n_ended > 0 else 'không'} | {r.cov * 100:.1f}% | "
                     f"{'xem hết' if r.cov >= 0.9 else 'chưa'} | {r.naive * 100:.1f}% | {int(r.n_seek)} · {int(r.seek_end)} |  |  |  |")
    lines += ["", "---", "", "# Dấu vết file 04 từng cặp", ""]
    for i, r in enumerate(sample.itertuples(), 1):
        lines += _trace_block(r, i, "Cặp")
    for i, r in enumerate(hard.itertuples(), 1):
        lines += _trace_block(r, f"K{i}", "Ca khó")
    open(OUT_CHECK, "w").write("\n".join(lines))


def _has_tabulate():
    try:
        import tabulate  # noqa: F401
        return True
    except ImportError:
        return False




def extra_zero_play():
    """Bổ sung cho insight 2: cặp mở mà không phát giây nào trông ra sao."""
    p = pair_table(v04)
    l_ = l.set_index("ma_hv")
    ex = set(l_[l_.nhom_lop.isin(["dev", "labcoach-k3", "(không ghi)"])].index) | {"HV0C9965"}
    t = traces[~traces.ma_hv.isin(ex)]
    B = set(t[t.thoi_diem_vn >= START].ma_hv)
    p = p[p.ma_hv.isin(B) & (p.t_open >= START) & p.dur.notna()]
    z = p[p["cov"] == 0]
    o = v04[v04.su_kien == "video_opened"].groupby(["ma_hv", "video"]).agg(max_mo=("mo_tu_giay", "max"), min_mo=("mo_tu_giay", "min"))
    z = z.join(o, on=["ma_hv", "video"])
    f = v04[v04.su_kien == "video_segments_flushed"].groupby(["ma_hv", "video"]).ly_do_ghi.agg(lambda s: set(s.dropna()))
    z = z.join(f.rename("lydo"), on=["ma_hv", "video"])
    print("\n## Bổ sung · cặp có video_opened nhưng log KHÔNG ghi đoạn phát nào (độ phủ = 0):", pct(len(z), len(p)))
    print("   mở 1 lần:", pct(int((z.n_open == 1).sum()), len(z)), "· mọi lượt mở đều xem tiếp chỗ cũ (mo_tu_giay>0):", pct(int((z.min_mo > 0).sum()), len(z)))
    print("   không có dòng flush nào:", pct(int(z.lydo.isna().sum()), len(z)),
          "· chỉ có flush 'hidden':", pct(int(z.lydo.map(lambda s: s == {"hidden"} if isinstance(s, set) else False).sum()), len(z)))
    print("   số người có ≥1 cặp như vậy:", z.ma_hv.nunique(), "/", p.ma_hv.nunique())


if __name__ == "__main__":
    run()
