import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import FancyBboxPatch, Patch, Rectangle
from matplotlib.lines import Line2D

for f in ["/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
          "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"]:
    fm.fontManager.addfont(f)
plt.rcParams["font.family"] = "Noto Sans CJK TC"
plt.rcParams["axes.unicode_minus"] = False

import os
OUT = os.environ.get("OUT", "/home/claude/reports/")
FULL = {"連江":"連江縣","臺北":"臺北市","基隆":"基隆市","桃園":"桃園市","新北":"新北市","宜蘭":"宜蘭縣","金門":"金門縣","苗栗":"苗栗縣","臺中":"臺中市","花蓮":"花蓮縣","彰化":"彰化縣","南投":"南投縣","澎湖":"澎湖縣","雲林":"雲林縣","臺東":"臺東縣","臺南":"臺南市","高雄":"高雄市","屏東":"屏東縣"}
C = {"國": "#1f4e9c", "民": "#1b9e4b", "眾": "#36c2cf", "無": "#6b6b6b"}
NAME = {"國": "國民黨", "民": "民進黨", "眾": "民眾黨", "無": "無黨籍"}
TXT = "#222222"
MUTED = "#666666"
FLIP = "#e8710a"

# (col,row,width,height)
pos = {
    "連江": (0, 0, 1, 1), "金門": (0, 3, 1, 1), "澎湖": (0, 5, 1, 1),
    "臺北": (3, 0, 1, 1), "基隆": (4, 0, 1, 1),
    "桃園": (2, 1, 1, 1), "新北": (3, 1, 1, 1),
    "新竹市": (1, 2, 1, 1), "新竹縣": (2, 2, 1, 1), "宜蘭": (3, 2, 1, 1),
    "苗栗": (1, 3, 1, 1), "臺中": (2, 3, 1, 1), "花蓮": (3, 3, 1, 2),
    "彰化": (1, 4, 1, 1), "南投": (2, 4, 1, 1),
    "雲林": (1, 5, 1, 1), "嘉義市": (2, 5, 1, 1), "臺東": (3, 5, 1, 3),
    "嘉義縣": (1, 6, 2, 1),
    "臺南": (1, 7, 1, 1), "高雄": (2, 7, 1, 1),
    "屏東": (2, 8, 1, 1),
}
# 2022: (winner, party, share)
r22 = {
    "臺北": ("蔣萬安", "國", 42.29), "新北": ("侯友宜", "國", 62.42), "桃園": ("張善政", "國", 52.02),
    "臺中": ("盧秀燕", "國", 59.35), "臺南": ("黃偉哲", "民", 48.80), "高雄": ("陳其邁", "民", 58.10),
    "基隆": ("謝國樑", "國", 52.92), "新竹市": ("高虹安", "眾", 45.02), "新竹縣": ("楊文科", "國", 63.36),
    "苗栗": ("鍾東錦", "無", 42.66), "彰化": ("王惠美", "國", 56.75), "南投": ("許淑華", "國", 55.99),
    "雲林": ("張麗善", "國", 56.57), "嘉義市": ("黃敏惠", "國", 63.82), "嘉義縣": ("翁章梁", "民", 62.85),
    "屏東": ("周春米", "民", 49.09), "宜蘭": ("林姿妙", "國", 50.76), "花蓮": ("徐榛蔚", "國", 64.73),
    "臺東": ("饒慶鈴", "國", 61.22), "澎湖": ("陳光復", "民", 36.64), "金門": ("陳福海", "無", 49.34),
    "連江": ("王忠銘", "國", 50.99),
}
r26 = {
    "臺北": ("蔣萬安", "國", 53.72), "新北": ("李四川", "國", 51.21), "桃園": ("張善政", "國", 55.68),
    "臺中": ("何欣純", "民", 50.68), "臺南": ("陳亭妃", "民", 52.49), "高雄": ("賴瑞隆", "民", 52.90),
    "基隆": ("謝國樑", "國", 51.26), "新竹市": ("高虹安", "無", 57.44), "新竹縣": ("鄭朝方", "民", 57.35),
    "苗栗": ("鍾東錦", "國", 62.21), "彰化": ("陳素月", "民", 46.24), "南投": ("許淑華", "國", 62.50),
    "雲林": ("劉建國", "民", 49.21), "嘉義市": ("王美惠", "民", 53.28), "嘉義縣": ("蔡易餘", "民", 55.87),
    "屏東": ("周春米", "民", 61.46), "宜蘭": ("林國漳", "民", 53.74), "花蓮": ("游淑貞", "國", 37.66),
    "臺東": ("吳秀華", "國", 61.35), "澎湖": ("陳振中", "國", 42.24), "金門": ("陳玉珍", "國", 63.50),
    "連江": ("王忠銘", "國", 58.33),
}
recount = {"雲林": "差173票", "花蓮": "差357票"}
same_person = {"苗栗", "新竹市"}
flipped = {k for k in r26 if r26[k][1] != r22[k][1] and k not in same_person}

def draw_panel(ax, data, year, mark):
    ax.set_xlim(-0.15, 5.15)
    ax.set_ylim(9.15, -0.9)
    ax.set_aspect("equal")
    ax.axis("off")
    gap = 0.06
    for k, (c, r, w, h) in pos.items():
        name, p, s = data[k]
        x0, y0 = c + gap, r + gap
        ww, hh = w - 2 * gap, h - 2 * gap
        rect = FancyBboxPatch((x0, y0), ww, hh, boxstyle="round,pad=0,rounding_size=0.08",
                              fc=C[p], ec="white", lw=1.5, zorder=2)
        ax.add_patch(rect)
        if mark and k in recount:
            pass
        if mark and k in flipped:
            ax.add_patch(FancyBboxPatch((x0 + 0.02, y0 + 0.02), ww - 0.04, hh - 0.04,
                                        boxstyle="round,pad=0,rounding_size=0.08",
                                        fc="none", ec=FLIP, lw=3.2, zorder=4))
        if mark and k in same_person:
            ax.add_patch(FancyBboxPatch((x0 + 0.03, y0 + 0.03), ww - 0.06, hh - 0.06,
                                        boxstyle="round,pad=0,rounding_size=0.08",
                                        fc="none", ec="white", lw=1.8, ls=(0, (3, 2)), zorder=4))
        cx, cy = c + w / 2, r + h / 2
        ax.text(cx, cy - 0.22, FULL.get(k, k), ha="center", va="center", color="white",
                fontsize=10, fontweight="bold", zorder=5)
        ax.text(cx, cy + 0.05, name, ha="center", va="center", color="white", fontsize=7.6, zorder=5)
        ax.text(cx, cy + 0.29, f"{p} {s:.1f}%", ha="center", va="center", color="white",
                fontsize=7.4, zorder=5)
        if mark and k in recount:
            ax.text(cx, cy + 0.62 if h > 1 else cy + 0.47, "", zorder=5)
            # place recount badge below the name block, inside the tile for tall tiles,
            # or as a badge at the tile's top-left corner for single tiles
            if h > 1:
                ax.text(cx, cy + 0.65, f"重新計票\n{recount[k]}", ha="center", va="center",
                        color=TXT, fontsize=7, zorder=6,
                        bbox=dict(boxstyle="round,pad=0.2", fc="#ffd166", ec="none"))
            else:
                ax.text(x0 + ww - 0.12, y0 + 0.02, "重計", ha="center", va="center",
                        color=TXT, fontsize=6.8, fontweight="bold", zorder=6,
                        bbox=dict(boxstyle="round,pad=0.15", fc="#ffd166", ec="none"))
    # island separator
    ax.plot([0.98, 0.98], [-0.1, 6.2], color="#bbbbbb", lw=0.8, ls=":", zorder=1)
    ax.text(0.5, 6.45, "離島", ha="center", va="top", fontsize=8, color=MUTED)
    cnt = {}
    for v in data.values():
        cnt[v[1]] = cnt.get(v[1], 0) + 1
    order = ["國", "民", "眾", "無"]
    s = "　".join(f"{NAME[p]} {cnt.get(p,0)}" for p in order)
    ax.text(2.5, -0.55, f"{year}", ha="center", va="center", fontsize=17, fontweight="bold", color=TXT)
    ax.text(2.5, 9.05, s, ha="center", va="center", fontsize=9.5, color=TXT)

fig, axes = plt.subplots(1, 2, figsize=(12, 10.2))
draw_panel(axes[0], r22, "2022（含嘉義市 12/18 延後投票）", False)
draw_panel(axes[1], r26, "2026（初步計票）", True)
fig.suptitle("九合一縣市長政黨板塊：2022 vs 2026（示意格狀圖，非實際地理比例）",
             fontsize=15, fontweight="bold", color=TXT, y=0.985)
handles = [Patch(fc=C[p], label=NAME[p]) for p in ["國", "民", "眾", "無"]]
handles += [Patch(fc="white", ec=FLIP, lw=2.5, label="政黨易手（相對2022）"),
            Patch(fc="white", ec="#555555", lw=1.5, ls=(0, (3, 2)), label="同一人換黨籍（苗栗、新竹市）"),
            Patch(fc="#ffd166", label="重新計票中（雲林差173票、花蓮差357票）")]
fig.legend(handles=handles, loc="lower center", ncol=4, frameon=False, fontsize=9.5,
           bbox_to_anchor=(0.5, 0.035))
fig.text(0.5, 0.012, "資料：2022 英文維基百科（整理自中選會）；2026 數位時代/中央社/鉅亨網整理之中選會初步開票（11/29），"
         "中選會預定 12/4 公告。格內百分比為當選人（或得票最高者）得票率。",
         ha="center", fontsize=8, color=MUTED)
plt.subplots_adjust(left=0.01, right=0.99, top=0.95, bottom=0.10, wspace=0.02)
fig.savefig(OUT + "2026九合一_板塊圖.png", dpi=150, facecolor="white")
plt.close(fig)

# ---------- bar charts ----------
def grouped(fname, title, parties, v22, v26, total22, total26, note):
    fig, ax = plt.subplots(figsize=(9, 5.4))
    import numpy as np
    x = np.arange(len(parties))
    w = 0.36
    for i, p in enumerate(parties):
        col = C[p]
        b1 = ax.bar(x[i] - w / 2 - 0.01, v22[i], w, color=col, alpha=0.38, edgecolor=col, lw=1.2, hatch="///")
        b2 = ax.bar(x[i] + w / 2 + 0.01, v26[i], w, color=col)
        ymax = max(max(v22), max(v26))
        ax.text(x[i] - w / 2 - 0.01, v22[i] + ymax * 0.015, f"{v22[i]}", ha="center", va="bottom",
                fontsize=10, color=MUTED)
        ax.text(x[i] + w / 2 + 0.01, v26[i] + ymax * 0.015, f"{v26[i]}", ha="center", va="bottom",
                fontsize=11, fontweight="bold", color=TXT)
        d = v26[i] - v22[i]
        ax.text(x[i], -ymax * 0.13, f"{'+' if d>0 else ''}{d}", ha="center", va="top", fontsize=10.5,
                color=TXT, fontweight="bold")
    lbl = [NAME[p] if p != "無" else "無黨籍及其他" for p in parties] if total22 > 30 else [NAME[p] for p in parties]
    ax.set_xticks(x)
    ax.set_xticklabels(lbl, fontsize=11)
    ax.tick_params(axis="x", length=0, pad=4)
    ymax = max(max(v22), max(v26))
    ax.set_ylim(0, ymax * 1.15)
    for s in ["top", "right", "left"]:
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#999999")
    ax.yaxis.grid(True, color="#e5e5e5", lw=0.8)
    ax.set_axisbelow(True)
    ax.tick_params(axis="y", colors=MUTED, labelsize=9, length=0)
    ax.set_title(title, fontsize=14, fontweight="bold", color=TXT, loc="left", pad=28)
    ax.text(0, 1.04, f"斜線淡色 = 2022（共 {total22} 席）　實心 = 2026 初步（共 {total26} 席）　下方數字為增減",
            transform=ax.transAxes, fontsize=9, color=MUTED)
    leg = [Patch(fc="#888888", alpha=0.38, hatch="///", ec="#888888", label="2022"),
           Patch(fc="#888888", label="2026（初步）")]
    ax.legend(handles=leg, frameon=False, loc="upper right", fontsize=9.5)
    fig.text(0.01, 0.01, note, fontsize=8, color=MUTED)
    plt.subplots_adjust(left=0.07, right=0.98, top=0.86, bottom=0.17)
    fig.savefig(OUT + fname, dpi=150, facecolor="white")
    plt.close(fig)

grouped("2026九合一_縣市長席次.png", "縣市長席次：民進黨倍增至 10 席，國民黨減 3 席",
        ["國", "民", "眾", "無"], [14, 5, 1, 2], [11, 10, 0, 1], 22, 22,
        "資料：2022 數位時代/英文維基（國14含嘉義市12/18投票）；2026 中央社、數位時代、鉅亨網（初步）。雲林（差173票）、花蓮（差357票）重新計票中。")
grouped("2026九合一_議員席次.png", "縣市議員席次：國民黨仍居第一，民眾黨由 14 增至 34",
        ["國", "民", "眾", "無"], [367, 277, 14, 252], [344, 309, 34, 232], 910, 919,
        "資料：2022 英文維基（整理自中選會）；2026 聯合報、壹蘋、民報（初步）。總席次因選區調整由 910 增為 919。「無黨籍及其他」含小黨。")
print("ok")
