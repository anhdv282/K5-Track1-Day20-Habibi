"""Dựng dashboard Chặng 2 từ các bảng tổng hợp do chang2.py tính. Không đưa chữ người học vào ảnh hay HTML."""
import numpy as np
import pandas as pd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyBboxPatch  # noqa: E402

INK, MUTED, GRID = "#1f2937", "#6b7280", "#e5e7eb"
C_MAIN, C_ALT, C_WARN, C_OK = "#2563eb", "#f59e0b", "#dc2626", "#059669"
SO_LAUNCH = pd.Timestamp("2026-11-17")
START = pd.Timestamp("2026-10-06")
LAST_FULL_WEEK = pd.Period("2026-11-23", "W-SUN")


def pfmt(a, b):
    return f"{a / b * 100:.1f}%" if b else "–"


def wlabel(p):
    return f"{p.start_time:%d/%m}"


def survival(Pd):
    xs = np.arange(0, 101)
    cov = np.zeros(len(xs))
    for segs, d in zip(Pd.segs, Pd.dur):
        if not isinstance(segs, list) or not segs:
            continue
        pts = xs / 100 * d
        hit = np.zeros(len(xs), bool)
        for a, b in segs:
            hit |= (pts >= a - 0.5) & (pts <= b + 0.5)
        cov += hit
    return pd.DataFrame({"pct_do_dai": xs, "so_cap_da_xem_moc": cov.astype(int),
                         "pct_cap": (cov / len(Pd) * 100).round(1)})


def card(ax, title, value, sub, denom, compare, kind):
    ax.set_axis_off()
    col = C_OK if kind.startswith("outcome") else C_MAIN
    ax.add_patch(FancyBboxPatch((0.02, 0.04), 0.96, 0.92, boxstyle="round,pad=0.01,rounding_size=0.03",
                                fc="white", ec=GRID, lw=1.5, transform=ax.transAxes))
    ax.add_patch(FancyBboxPatch((0.02, 0.88), 0.96, 0.08, boxstyle="square,pad=0", fc=col, ec=col, transform=ax.transAxes))
    ax.text(0.06, 0.80, title, fontsize=12.5, weight="bold", color=INK, va="top", transform=ax.transAxes)
    ax.text(0.94, 0.80, kind, fontsize=9, color=col, va="top", ha="right", weight="bold", transform=ax.transAxes)
    ax.text(0.06, 0.62, value, fontsize=30, weight="bold", color=col, va="top", transform=ax.transAxes)
    ax.text(0.06, 0.33, sub, fontsize=9.5, color=INK, va="top", transform=ax.transAxes, wrap=True)
    ax.text(0.06, 0.21, "Mẫu số: " + denom, fontsize=9, color=MUTED, va="top", transform=ax.transAxes)
    ax.text(0.06, 0.11, compare, fontsize=9, color=MUTED, va="top", transform=ax.transAxes, style="italic")


LABELS = "work/3-labeling/labels.csv"
LEVEL_NAME = {0: "0 · không về bài\n(coc_loc, ngoai_bai)", 1: "1 · bị động\n(bam_nut, dap_ngan)", 2: "2 · chủ động\n(tu_hoi)",
              3: "3 · đào sâu\n(hoi_sau)", 4: "4 · kiến tạo\n(neu_y_rieng)"}
LEVEL = {"coc_loc": 0, "ngoai_bai": 0, "bam_nut": 1, "dap_ngan": 1, "tu_hoi": 2, "hoi_sau": 3, "neu_y_rieng": 4}


def activity_levels():
    """% tin theo mức 0–4 từ nhãn A của model (Chặng 3). None nếu chưa có nhãn."""
    try:
        lab = pd.read_csv(LABELS)
    except FileNotFoundError:
        return None
    if lab.empty:
        return None
    t = lab.nhan_A.map(LEVEL).value_counts().reindex(range(5), fill_value=0)
    out = pd.DataFrame({"so_tin": t.values, "pct": (t / t.sum() * 100).round(1).values}, index=[LEVEL_NAME[k] for k in t.index])
    return out


def segments():
    try:
        return pd.read_csv("work/analysis/chang4_segments.csv", index_col=0)
    except FileNotFoundError:
        return None


def build(agg, c05, e08, n07, out_png, out_html):
    Pd, B, EX = agg["Pd"], agg["B"], agg["EX"]
    weekly, pc, tab = agg["weekly"], agg["pc_learn"], agg["tab_learn"]
    cA, coh, pz = agg["cA"], agg["coh"], agg["pz"]

    # ---------- số cho thẻ
    w_last, w_prev = weekly.iloc[-1], weekly.iloc[-2]
    wl, wp = weekly.index[-1], weekly.index[-2]
    W1 = agg["w_learn"][1]
    c_big = pd.Period("2026-11-09", "W-SUN")
    c_prev = pd.Period("2026-11-02", "W-SUN")
    r_big = (int(tab.loc[c_big, 1]), int(tab.loc[c_big, "co_cohort"]))
    r_prev = (int(tab.loc[c_prev, 1]), int(tab.loc[c_prev, "co_cohort"]))
    act = (int(cA.act7.sum()), len(cA))
    a_big = cA[cA.cw == c_big]
    a_oct = cA[cA.cw == pd.Period("2026-10-12", "W-SUN")]
    n_pair = len(Pd)
    comp = int((Pd["cov"] >= 0.9).sum())
    ended = int((Pd.n_ended > 0).sum())
    pre = Pd[Pd.t_open < pd.Timestamp("2026-11-16")]
    post = Pd[Pd.t_open >= pd.Timestamp("2026-11-16")]
    cB = agg["cB"]
    ai_self = cB[~cB.auto].ma_hv.nunique()
    ai_any = cB.ma_hv.nunique()
    act_since, wrote, opened_so = agg["act_since"], agg["wrote"], agg["opened_so"]
    ai_p, n_p = int(pz.ai.sum()), len(pz)

    cards = [
        ("North Star · Người học đã chuẩn bị/tuần", f"{int(w_last.WPL_NSM)}",
         f"Tuần {wlabel(wl)}: có ≥1 video xem ≥90% (hợp đoạn) hoặc bản viết Sổ được nhận xét",
         f"người có hoạt động học trong tuần ({int(w_last.WAU_hoc)}) → {w_last['WPL/WAU_hoc %']:.1f}%",
         f"Tuần {wlabel(wp)}: {int(w_prev.WPL_NSM)} người ({w_prev['WPL/WAU_hoc %']:.1f}%)", "outcome (proxy)"),
        ("Retention tuần 1 (độ rộng)", pfmt(*W1),
         "Cohort theo tuần của dấu vết đầu tiên; quay lại = có hoạt động học ở tuần kế tiếp",
         f"{W1[1]} người mới từ 06/10 (cohort đủ 1 tuần quan sát), tử số {W1[0]}",
         f"Cohort 09/11: {pfmt(*r_big)} ({r_big[0]}/{r_big[1]}) · cohort 02/11: {pfmt(*r_prev)}", "retention"),
        ("Activation D7", pfmt(*act),
         "Người mới xem ≥90% (hợp đoạn) ít nhất 1 video trong 7 ngày từ dấu vết đầu tiên",
         f"{act[1]} người mới có dấu vết đầu 06/10–23/11, tử số {act[0]}",
         f"Cohort 09/11: {pfmt(int(a_big.act7.sum()), len(a_big))} · cohort 12/10: {pfmt(int(a_oct.act7.sum()), len(a_oct))}", "activation"),
        ("Video · cặp người×video xem hết", pfmt(comp, n_pair),
         "Hợp các đoạn đã phát (đoạn trùng tính 1 lần) ≥ 90% độ dài video",
         f"{n_pair} cặp có video_opened từ 06/10, tử số {comp}",
         f"Trước 16/11: {pfmt(int((pre['cov'] >= .9).sum()), len(pre))} · từ 16/11: {pfmt(int((post['cov'] >= .9).sum()), len(post))}"
         f" · canh chừng: {pfmt(ai_p, n_p)} lần dừng trong 10 giây sau lời hỏi ngược", "output"),
        ("Trợ giảng AI · người dùng (tự viết)", pfmt(ai_self, len(B)),
         "Có ≥1 tin gửi AI KHÔNG phải câu tự điền do bấm nút (từ 06/10)",
         f"{len(B)} người hoạt động từ 06/10, tử số {ai_self}",
         f"Tính cả tin bấm nút: {pfmt(ai_any, len(B))} ({ai_any})", "output"),
        ("Sổ hiểu bài · viết ≥1 ý", pfmt(len(wrote & act_since), len(act_since)),
         "Có bản viết (che_do = viet) trong 07 hoặc so_hieu_bai_reviewed",
         f"{len(act_since)} người hoạt động từ 17/11, tử số {len(wrote & act_since)}",
         f"Mở tab sổ: {pfmt(len(opened_so & act_since), len(act_since))} · viết/mở: {pfmt(len(wrote & opened_so), len(opened_so))}", "outcome (proxy)"),
    ]

    # ---------- dữ liệu biểu đồ
    surv = survival(Pd)
    ch = cB[cB.vi_tri_trong_video_giay.notna()].copy()
    e = e08[~e08.ma_hv.isin(EX) & (e08.thoi_diem_vn >= SO_LAUNCH)].copy()
    e["d"] = e.thoi_diem_vn.dt.normalize()
    days = pd.date_range(SO_LAUNCH, "2026-11-30")
    so_daily = pd.DataFrame({
        "mo_so": e[e.su_kien == "so_hieu_bai_opened"].groupby("d").ma_hv.nunique(),
        "viet_duoc_nhan_xet": e[e.su_kien == "so_hieu_bai_reviewed"].groupby("d").ma_hv.nunique(),
        "viet_lai_sau_nhan_xet": e[(e.su_kien == "so_hieu_bai_reviewed") & (e.lan_nho_nhan_xet > 1)].groupby("d").ma_hv.nunique(),
    }).reindex(days).fillna(0).astype(int)
    so_daily.index.name = "ngay"

    # ---------- vẽ
    fig = plt.figure(figsize=(22, 36), dpi=100, facecolor="#f8fafc")
    gs = fig.add_gridspec(10, 6, height_ratios=[0.45, 1.0, 1.0, 0.18, 2.0, 0.3, 2.0, 0.22, 1.9, 2.0], hspace=0.5, wspace=0.4,
                          left=0.07, right=0.95, top=0.978, bottom=0.04)
    t = fig.add_subplot(gs[0, :]); t.set_axis_off()
    t.text(0, 1.0, "Preclass · Sản phẩm có giúp người học chuẩn bị trước buổi lớp không?", fontsize=24, weight="bold", color=INK, va="top")
    t.text(0, 0.5, f"Data 06/10–30/11/2026 (bản xuất 30/11) · đã loại {len(EX)} tài khoản (dev, labcoach-k3, (không ghi), 1 tài khoản giống QA) · "
           f"{len(B)} người hoạt động · nhịp đo: TUẦN (T2–CN), tuần 30/11 chỉ có 1 ngày nên không tính", fontsize=12, color=MUTED, va="top")
    t.text(0, -0.25, "A · Tổng quan (6 thẻ · xanh lá = outcome, xanh dương = output/hành vi · mỗi thẻ ghi mẫu số)", fontsize=17, weight="bold", color=INK, va="top")
    hdr = fig.add_subplot(gs[1, :]); hdr.set_axis_off()
    for i, cd in enumerate(cards):
        ax = fig.add_subplot(gs[1 + i // 3, (i % 3) * 2:(i % 3) * 2 + 2])
        card(ax, *cd)
    a = fig.add_subplot(gs[3, :]); a.set_axis_off()
    a.text(0, 0.5, "B · Theo tính năng (3 tính năng), retention theo cohort, mức hoạt động với trợ giảng AI", fontsize=17, weight="bold", color=INK, va="center")

    def style(ax, title, q, note=None, note_y=-0.2):
        ax.set_title(title, fontsize=13.5, weight="bold", color=INK, loc="left", pad=24)
        ax.text(0, 1.02, "Trả lời câu hỏi: " + q, fontsize=10.5, color=C_MAIN, weight="bold", transform=ax.transAxes)
        if note:
            ax.text(0, note_y, note, fontsize=9, color=MUTED, transform=ax.transAxes, va="top")
        ax.grid(color=GRID, lw=0.8); ax.set_axisbelow(True)
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
        ax.tick_params(colors=INK, labelsize=10)

    # Video survival
    ax = fig.add_subplot(gs[4, 0:2])
    ax.plot(surv.pct_do_dai, surv.pct_cap, color=C_MAIN, lw=2.5)
    ax.fill_between(surv.pct_do_dai, surv.pct_cap, color=C_MAIN, alpha=0.08)
    for x in (10, 50, 90):
        y = surv.pct_cap[x]
        ax.annotate(f"{y:.0f}%", (x, y), textcoords="offset points", xytext=(0, 8), ha="center", fontsize=10, color=INK)
    z = int((Pd["cov"] == 0).sum())
    ax.annotate(f"{z / len(Pd) * 100:.0f}% cặp có video_opened nhưng log không ghi đoạn phát nào\n({z}/{len(Pd)}): thiếu đoạn trong log, chưa chắc là không xem", (1, surv.pct_cap[1]), xytext=(8, 82),
                fontsize=10, color=C_WARN, arrowprops=dict(arrowstyle="->", color=C_WARN))
    ax.set_xlabel("vị trí trong video (% độ dài)"); ax.set_ylabel("% cặp có đoạn đã phát phủ vị trí đó")
    ax.set_ylim(0, 100); ax.set_xlim(0, 100)
    style(ax, "Video · độ phủ theo vị trí", "đoạn nào của video được log ghi là đã phát?",
          f"{len(Pd)} cặp người×video có video_opened từ 06/10 (588 người).\n"
          "Đo đoạn phát CÓ TRONG LOG, không phải hành vi thật:\ntua qua tạo khoảng trống; cặp không có flush nằm ở 0%", note_y=-0.12)

    # AI scatter
    ax = fig.add_subplot(gs[4, 2:4])
    rng = np.random.default_rng(0)
    for auto, col, lab in [(False, C_MAIN, "tự viết"), (True, C_ALT, "câu tự điền (bấm nút)")]:
        x = ch[ch.auto == auto]
        ax.scatter(x.vi_tri_trong_video_giay, x.ngay_hoc + rng.uniform(-0.3, 0.3, len(x)), s=10, alpha=0.45, color=col,
                   label=f"{lab} ({len(x)})", edgecolors="none")
    ax.set_xlabel("vi_tri_trong_video_giay (giây)"); ax.set_ylabel("ngay_hoc")
    ax.set_xlim(0, min(900, ch.vi_tri_trong_video_giay.quantile(0.99) * 1.05))
    ax.invert_yaxis(); ax.legend(fontsize=9.5, loc="lower right", frameon=False)
    style(ax, "Trợ giảng AI", "người học hỏi AI lúc nào, ở đoạn nào của bài?",
          f"Mỗi chấm = 1 tin trong 05 (người hoạt động, từ 06/10);\ncó vị trí trong video: {len(ch)}/{len(cB)} tin", note_y=-0.12)

    # Sổ daily
    ax = fig.add_subplot(gs[4, 4:6])
    xs = np.arange(len(so_daily))
    ax.bar(xs - 0.27, so_daily.mo_so, 0.27, color="#93c5fd", label="mở sổ")
    ax.bar(xs, so_daily.viet_duoc_nhan_xet, 0.27, color=C_MAIN, label="viết & được nhận xét")
    ax.bar(xs + 0.27, so_daily.viet_lai_sau_nhan_xet, 0.27, color=C_OK, label="viết lại (lần nhận xét ≥2)")
    ax.set_xticks(xs, [f"{d:%d/%m}" for d in so_daily.index], rotation=45, fontsize=9)
    ax.set_ylabel("số người"); ax.legend(fontsize=9.5, frameon=False)
    style(ax, "Sổ hiểu bài", "từ ngày ra mắt 17/11, bao nhiêu người dùng và dùng tới đâu?",
          "Số người khác nhau mỗi ngày (08, sau lọc):\nmở sổ → viết và được nhận xét → viết lại", note_y=-0.2)

    # Cohort heatmap
    ax = fig.add_subplot(gs[6, 0:3])
    big = tab[tab.co_cohort >= 20].index
    H = pc.loc[big, [k for k in (0, 1, 2, 3) if k in pc.columns]]
    im = ax.imshow(H.values.astype(float), cmap="Blues", vmin=0, vmax=100, aspect="auto")
    for i in range(H.shape[0]):
        for j in range(H.shape[1]):
            val = H.values[i, j]
            if pd.notna(val):
                n = int(tab.loc[H.index[i], H.columns[j]])
                ax.text(j, i, f"{val:.0f}%\n({n})", ha="center", va="center", fontsize=11,
                        color="white" if val > 55 else INK)
            else:
                ax.text(j, i, "chưa đủ\nthời gian", ha="center", va="center", fontsize=9, color=MUTED)
    ax.set_xticks(range(H.shape[1]), [f"Tuần {k}" for k in H.columns])
    ax.set_yticks(range(H.shape[0]), [f"{wlabel(p)}\nn={int(tab.loc[p, 'co_cohort'])}" for p in H.index])
    ax.tick_params(labelsize=10.5)
    style(ax, "Retention theo cohort tuần", "người mới của mỗi tuần còn quay lại học ở tuần 1, 2, 3 không?",
          "% cohort có hoạt động học (luật N5-B) ở tuần thứ k. Cohort = tuần (T2–CN) của dấu vết đầu tiên, không phải ngày tạo tài khoản; "
          "chỉ cohort ≥20 người", note_y=-0.1)
    ax.grid(False)

    # Trợ giảng AI · mức hoạt động theo nhãn A (Chặng 3, model prompt v1)
    lvl = activity_levels()
    if lvl is not None:
        ax = fig.add_subplot(gs[6, 3:6])
        ps = ax.get_position(); ax.set_position([ps.x0 + 0.08, ps.y0, ps.width - 0.08, ps.height])  # chừa chỗ cho nhãn trục
        n = int(lvl.so_tin.sum())
        cols = ["#cbd5e1", "#93c5fd", "#60a5fa", "#2563eb", "#1e3a8a"]
        ys = np.arange(len(lvl))[::-1]
        ax.barh(ys, lvl.pct, color=cols, height=0.6)
        for y, (_, rw) in zip(ys, lvl.iterrows()):
            ax.text(rw.pct + 0.8, y, f"{rw.pct:.0f}% ({int(rw.so_tin)}/{n})", va="center", fontsize=11, color=INK)
        ax.set_yticks(ys, lvl.index); ax.set_xlim(0, max(lvl.pct) * 1.35); ax.set_xlabel("% số tin trong mẫu")
        ax.tick_params(axis="y", labelsize=10.5)
        style(ax, "Trợ giảng AI · mức hoạt động trong tin nhắn", "người học dùng AI chủ động tới đâu?",
              f"Mẫu ngẫu nhiên {n} tin của 05 (lọc 80 tài khoản), cả kỳ 05. Nhãn A do model gắn (prompt.md);\n"
              "trên 30 tin phiếu tay, model prompt v1 khớp nhãn chốt 27/30.", note_y=-0.1)
        ax.grid(axis="y", visible=False)

    hd = fig.add_subplot(gs[7, :]); hd.set_axis_off()
    hd.text(0, 0.5, "Bằng chứng cho insight 1 (không thuộc phần B)", fontsize=15, weight="bold", color=INK, va="center")
    # Surface growth vs retention
    ax = fig.add_subplot(gs[8, 1:5])
    wk_ = weekly[weekly.index >= pd.Period("2026-10-12", "W-SUN")]
    xs = np.arange(len(wk_))
    ax.bar(xs, wk_.WAU_hoc, color="#bfdbfe", label="người có hoạt động học (WAU học)")
    ax.bar(xs, wk_.WPL_NSM, color=C_MAIN, width=0.5, label="North Star: người đã chuẩn bị")
    ax.plot(xs, wk_.nguoi_moi, color=INK, marker="o", lw=1.5, label="người mới trong tuần")
    ax.set_xticks(xs, [wlabel(p) for p in wk_.index]); ax.set_ylabel("số người")
    ax2 = ax.twinx()
    r1 = [pc.loc[p, 1] if (p in pc.index and tab.loc[p, "co_cohort"] >= 20 and pd.notna(pc.loc[p, 1])) else np.nan for p in wk_.index]
    ax2.plot(xs, r1, color=C_WARN, marker="s", lw=2, label="retention tuần 1 của cohort tuần đó (%)")
    for x, y in zip(xs, r1):
        if pd.notna(y):
            ax2.annotate(f"{y:.0f}%", (x, y), textcoords="offset points", xytext=(8, 6), color=C_WARN, fontsize=10.5)
    ax2.set_ylim(0, 100); ax2.set_ylabel("% retention tuần 1", color=C_WARN)
    ax2.spines["top"].set_visible(False)
    h1, l1 = ax.get_legend_handles_labels(); h2, l2 = ax2.get_legend_handles_labels()
    ax.legend(h1 + h2, l1 + l2, fontsize=9.5, loc="upper left", frameon=False)
    style(ax, "Insight 1 · Tăng trưởng bề mặt", "người mới tăng vọt tuần 09/11 có đi kèm giữ chân tốt hơn không?",
          "Cột: số người theo tuần (người hoạt động, luật N5-B). Đường đỏ: % W1 của cohort tuần đó (chỉ cohort ≥20 người)", note_y=-0.1)

    # Part C · phân nhóm (Chặng 4, chang4.py ghi work/analysis/chang4_segments.csv)
    seg = segments()
    ax = fig.add_subplot(gs[9, :]) if seg is None else fig.add_subplot(gs[9, 0:4])
    if seg is None:
        ax.set_axis_off()
        ax.text(0.5, 0.5, "C · Phân nhóm người dùng: chạy chang4.py", ha="center", fontsize=16, color=MUTED, transform=ax.transAxes)
    else:
        mets = [("pct_cap_xem_het", "% cặp người×video xem hết (≥90%)", "cap_xem_het", "cap_video"),
                ("pct_tu_viet", "% người có tin tự viết cho AI", "nguoi_tu_viet", "so_nguoi"),
                ("pct_reply", "% người trả lời lời AI (reply)", "nguoi_reply_ai", "so_nguoi"),
                ("pct_so", "% người có Sổ được nhận xét", "nguoi_so_nhan_xet", "so_nguoi")]
        cols = ["#93c5fd", C_MAIN, C_ALT, C_OK]
        xs = np.arange(len(seg)); w = 0.2
        for i, ((k, lab, a, b), col) in enumerate(zip(mets, cols)):
            v = seg[a] / seg[b] * 100
            bars = ax.bar(xs + (i - 1.5) * w, v, w, color=col, label=lab)
            for x, y, na, nb in zip(xs + (i - 1.5) * w, v, seg[a], seg[b]):
                ax.text(x, y + 1.2, f"{y:.0f}%\n{int(na)}/{int(nb)}", ha="center", fontsize=8.5, color=INK)
        ax.set_xticks(xs, [f"{i}\n{int(r.so_nguoi)} người · {r.pct_nguoi_hd:.1f}% người hoạt động" for i, r in seg.iterrows()], fontsize=10.5)
        ax.set_ylim(0, 100); ax.set_ylabel("%"); ax.legend(fontsize=9.5, frameon=False, loc="upper left", ncol=2)
        style(ax, "C · Phân nhóm người dùng × ba tính năng", "nhóm nào dùng tính năng nào, pro user khác số đông ở đâu?",
              "588 người hoạt động (N2-B), kỳ 06/10–30/11. Ghé qua: <3 ngày có hoạt động học · Học đều: ≥3 ngày, chưa chủ động · "
              "Học chủ động: ≥3 ngày VÀ (≥5 tin tự viết HOẶC ≥2 reply bạn học AI HOẶC ≥1 Sổ được nhận xét).\n"
              "Cột AI và Sổ là trục dùng để chia nhóm nên khác nhau là đương nhiên; cột xem hết KHÔNG dùng để chia nhóm.", note_y=-0.2)
        ax2 = fig.add_subplot(gs[9, 4:6]); ax2.set_axis_off()
        ax2.text(0, 0.95, "Đọc phần C", fontsize=13.5, weight="bold", color=INK, va="top", transform=ax2.transAxes)
        ax2.text(0, 0.82, "• Học đều xem hết 62,5%, pro user 59,8%:\n  hỏi AI nhiều KHÔNG đi kèm xem hết nhiều hơn.\n\n"
                 "• 4 pro user đọc kỹ (157 tin, nhãn A):\n  45/157 = 28,7% tin hoi_sau/neu_y_rieng;\n  "
                 "khi trả lời bạn học AI: 23/49 = 46,9%.\n  1/4 người chủ yếu nhắn nhiều, nông\n  (15/49 tin mức 0).\n\n"
                 "• Học đều: chỉ 4/81 người từng reply AI.",
                 fontsize=11, color=INK, va="top", transform=ax2.transAxes, linespacing=1.4)
    fig.savefig(out_png, facecolor=fig.get_facecolor())
    plt.close(fig)

    # ---------- HTML nguồn: chỉ bảng tổng hợp
    kpi = pd.DataFrame([{"the": c[0], "con_so": c[1], "dinh_nghia": c[2], "mau_so": c[3], "so_sanh": c[4], "loai": c[5]} for c in cards])
    ch["bin_giay"] = (ch.vi_tri_trong_video_giay // 60 * 60).astype(int)
    scat = ch.groupby(["ngay_hoc", "bin_giay", "auto"]).size().unstack(fill_value=0).rename(columns={False: "tu_viet", True: "tu_dien"})
    tab_out = tab.copy(); tab_out.index = [wlabel(p) for p in tab_out.index]
    pc_out = pc.round(1).copy(); pc_out.index = [wlabel(p) for p in pc_out.index]
    wk_out = weekly.copy(); wk_out.index = [wlabel(p) for p in wk_out.index]
    parts = [
        ("A · Thẻ KPI (mỗi thẻ có mẫu số)", kpi.to_html(index=False)),
        ("B · Video · độ phủ theo vị trí: % cặp có đoạn đã phát (trong log) phủ mốc x% — trả lời: đoạn nào của video được log ghi là đã phát?", surv.to_html(index=False)),
        ("B · Trợ giảng AI · số tin theo ngay_hoc × khoảng 60 giây — trả lời: hỏi AI lúc nào, ở đoạn nào?", scat.to_html()),
        ("B · Sổ hiểu bài · theo ngày từ 17/11 — trả lời: từ ngày ra mắt, bao nhiêu người dùng, dùng tới đâu?", so_daily.to_html()),
        ("B · Cohort retention · số tuyệt đối — trả lời: người mới mỗi tuần còn quay lại học không?", tab_out.to_html()),
        ("B · Cohort retention · %", pc_out.to_html()),
        ("B · Trợ giảng AI · mức hoạt động (nhãn A do model gắn, mẫu 300 tin, labels.csv) — trả lời: người học dùng AI chủ động tới đâu?",
         activity_levels().rename(index=lambda x: x.replace(chr(10), " ")).to_html() if activity_levels() is not None else "<p>chưa có nhãn</p>"),
        ("Bằng chứng insight 1 · Theo tuần: WAU, North Star, người mới", wk_out.to_html()),
        ("C · Phân nhóm người dùng × ba tính năng (chang4.py) — trả lời: nhóm nào dùng tính năng nào?",
         segments().to_html() if segments() is not None else "<p>chưa chạy chang4.py</p>"),
        ("Phụ lục · N1 · So phương án lọc", agg["n1"].round(1).to_html()),
    ]
    html = ["<!DOCTYPE html><html lang='vi'><head><meta charset='utf-8'><title>Preclass · Chặng 2 · bảng tổng hợp</title>",
            "<style>body{font-family:system-ui,sans-serif;max-width:1100px;margin:24px auto;color:#1f2937;padding:0 16px}"
            "table{border-collapse:collapse;font-size:13px;margin:8px 0 28px}td,th{border:1px solid #e5e7eb;padding:4px 8px;text-align:right}"
            "th{background:#f3f4f6}h2{margin-top:32px}</style></head><body>",
            "<h1>Preclass · Chặng 2 · nguồn dashboard</h1>",
            "<p>Chỉ chứa bảng đã tổng hợp, sinh bởi <code>work/analysis/chang2.py</code>. Không có data gốc hay chữ người học. "
            "Ảnh: <code>dashboard.png</code>.</p><img src='dashboard.png' style='width:100%;border:1px solid #e5e7eb'>"]
    for h, tb in parts:
        html += [f"<h2>{h}</h2>", tb]
    html.append("</body></html>")
    open(out_html, "w").write("\n".join(html))
