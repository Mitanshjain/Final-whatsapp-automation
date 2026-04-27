# import os
# import matplotlib
# matplotlib.use('Agg')
# import matplotlib.pyplot as plt
# import numpy as np

# def _try_float(val):
#     try: return float(val)
#     except: return None

# def _base(fig, ax):
#     fig.patch.set_facecolor("#F0F4F8")
#     ax.set_facecolor("#FFFFFF")
#     ax.spines["top"].set_visible(False)
#     ax.spines["right"].set_visible(False)

# def _save(path):
#     plt.tight_layout()
#     plt.savefig(path, dpi=140, bbox_inches="tight")
#     plt.close()

# def generate_chart(data, keys, chart_dir):
#     try:
#         if len(keys) < 2 or not data: return []
#         x_col = keys[0]
#         y_col = next((k for k in keys[1:] if _try_float(data[0][k]) is not None), None)
#         if not y_col: return []

#         rows   = data[:10]
#         labels = [str(r[x_col])[:12] for r in rows]
#         vals   = [_try_float(r[y_col]) or 0 for r in rows]
#         mx     = max(vals) or 1
#         fmt    = plt.FuncFormatter(lambda x, _: f"{x:,.0f}")
#         os.makedirs(chart_dir, exist_ok=True)
#         paths  = []

#         # Bar
#         fig, ax = plt.subplots(figsize=(9, 4)); _base(fig, ax)
#         bars = ax.bar(labels, vals, color=plt.cm.cool(np.linspace(0.3, 0.85, len(labels))),
#                       edgecolor="#1B6CA8", linewidth=0.7, width=0.6)
#         for b, v in zip(bars, vals):
#             ax.text(b.get_x()+b.get_width()/2, b.get_height()+mx*0.01,
#                     f"{v:,.0f}", ha="center", va="bottom", fontsize=7, fontweight="bold", color="#2C3E50")
#         ax.set_title(f"{y_col.replace('_',' ').title()} by {x_col.replace('_',' ').title()} — Bar Chart",
#                      fontsize=10, fontweight="bold", color="#0D1B2A")
#         ax.tick_params(axis="x", rotation=30, labelsize=7)
#         ax.yaxis.set_major_formatter(fmt)
#         ax.grid(axis="y", alpha=0.25, linestyle="--")
#         p = os.path.join(chart_dir, "chart_bar.png"); _save(p); paths.append(p)

#         # Line
#         fig, ax = plt.subplots(figsize=(9, 4)); _base(fig, ax)
#         ax.plot(range(len(labels)), vals, marker="o", color="#1B6CA8",
#                 linewidth=2, markersize=6, markerfacecolor="#3AAFDA")
#         ax.fill_between(range(len(labels)), vals, alpha=0.12, color="#1B6CA8")
#         for i, v in enumerate(vals):
#             ax.text(i, v+mx*0.02, f"{v:,.0f}", ha="center", fontsize=7, color="#2C3E50")
#         ax.set_xticks(range(len(labels)))
#         ax.set_xticklabels(labels, rotation=30, fontsize=7)
#         ax.yaxis.set_major_formatter(fmt)
#         ax.grid(alpha=0.2, linestyle="--")
#         ax.set_title(f"{y_col.replace('_',' ').title()} Trend — Line Chart",
#                      fontsize=10, fontweight="bold", color="#0D1B2A")
#         p = os.path.join(chart_dir, "chart_line.png"); _save(p); paths.append(p)

#         # Pie
#         fig, ax = plt.subplots(figsize=(7, 5))
#         fig.patch.set_facecolor("#F0F4F8")
#         _, texts, autotexts = ax.pie(
#             vals, labels=labels, autopct="%1.1f%%",
#             colors=plt.cm.Set3(np.linspace(0, 1, len(labels))),
#             explode=[0.04]*len(labels), startangle=140,
#             pctdistance=0.82, wedgeprops={"edgecolor": "white", "linewidth": 1.2}
#         )
#         for t in texts: t.set_fontsize(7)
#         for at in autotexts: at.set_fontsize(7); at.set_color("#2C3E50")
#         ax.set_title(f"{y_col.replace('_',' ').title()} Distribution — Pie Chart",
#                      fontsize=10, fontweight="bold", color="#0D1B2A")
#         p = os.path.join(chart_dir, "chart_pie.png"); _save(p); paths.append(p)

#         return paths
#     except Exception:
#         plt.close(); return []


import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

def _try_float(val):
    try: return float(val)
    except: return None

def _base(fig, ax):
    fig.patch.set_facecolor("#F0F4F8")
    ax.set_facecolor("#FFFFFF")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

def _save(path):
    plt.tight_layout()
    plt.savefig(path, dpi=140, bbox_inches="tight")
    plt.close()

def generate_chart(data, keys, chart_dir, chart_config=None):
    try:
        if len(keys) < 2 or not data: return []

        # Use AI-recommended columns or fall back to defaults
        x_col = None
        y_col = None
        chart_types = ["bar"]  # default

        if chart_config:
            ai_x = chart_config.get("x_col")
            ai_y = chart_config.get("y_col")
            chart_types = chart_config.get("chart_types") or ["bar"]
            if ai_x and ai_x in keys:
                x_col = ai_x
            if ai_y and ai_y in keys and _try_float(data[0].get(ai_y)) is not None:
                y_col = ai_y

        if not x_col:
            x_col = keys[0]
        if not y_col:
            y_col = next((k for k in keys if k != x_col and _try_float(data[0].get(k)) is not None), None)
        if not y_col: return []

        rows   = data[:10]
        labels = [str(r[x_col])[:12] for r in rows]
        vals   = [_try_float(r[y_col]) or 0 for r in rows]
        mx     = max(vals) or 1
        fmt    = plt.FuncFormatter(lambda x, _: f"{x:,.0f}")
        os.makedirs(chart_dir, exist_ok=True)
        paths  = []

        for ct in chart_types:
            ct = ct.lower().strip()

            if ct == "bar":
                fig, ax = plt.subplots(figsize=(9, 4)); _base(fig, ax)
                bars = ax.bar(labels, vals, color=plt.cm.cool(np.linspace(0.3, 0.85, len(labels))),
                              edgecolor="#1B6CA8", linewidth=0.7, width=0.6)
                for b, v in zip(bars, vals):
                    ax.text(b.get_x()+b.get_width()/2, b.get_height()+mx*0.01,
                            f"{v:,.0f}", ha="center", va="bottom", fontsize=7, fontweight="bold", color="#2C3E50")
                ax.set_title(f"{y_col.replace('_',' ').title()} by {x_col.replace('_',' ').title()} — Bar Chart",
                             fontsize=10, fontweight="bold", color="#0D1B2A")
                ax.tick_params(axis="x", rotation=30, labelsize=7)
                ax.yaxis.set_major_formatter(fmt)
                ax.grid(axis="y", alpha=0.25, linestyle="--")
                p = os.path.join(chart_dir, "chart_bar.png"); _save(p); paths.append(p)

            elif ct == "line":
                fig, ax = plt.subplots(figsize=(9, 4)); _base(fig, ax)
                ax.plot(range(len(labels)), vals, marker="o", color="#1B6CA8",
                        linewidth=2, markersize=6, markerfacecolor="#3AAFDA")
                ax.fill_between(range(len(labels)), vals, alpha=0.12, color="#1B6CA8")
                for i, v in enumerate(vals):
                    ax.text(i, v+mx*0.02, f"{v:,.0f}", ha="center", fontsize=7, color="#2C3E50")
                ax.set_xticks(range(len(labels)))
                ax.set_xticklabels(labels, rotation=30, fontsize=7)
                ax.yaxis.set_major_formatter(fmt)
                ax.grid(alpha=0.2, linestyle="--")
                ax.set_title(f"{y_col.replace('_',' ').title()} Trend — Line Chart",
                             fontsize=10, fontweight="bold", color="#0D1B2A")
                p = os.path.join(chart_dir, "chart_line.png"); _save(p); paths.append(p)

            elif ct == "pie":
                fig, ax = plt.subplots(figsize=(7, 5))
                fig.patch.set_facecolor("#F0F4F8")
                _, texts, autotexts = ax.pie(
                    vals, labels=labels, autopct="%1.1f%%",
                    colors=plt.cm.Set3(np.linspace(0, 1, len(labels))),
                    explode=[0.04]*len(labels), startangle=140,
                    pctdistance=0.82, wedgeprops={"edgecolor": "white", "linewidth": 1.2}
                )
                for t in texts: t.set_fontsize(7)
                for at in autotexts: at.set_fontsize(7); at.set_color("#2C3E50")
                ax.set_title(f"{y_col.replace('_',' ').title()} Distribution — Pie Chart",
                             fontsize=10, fontweight="bold", color="#0D1B2A")
                p = os.path.join(chart_dir, "chart_pie.png"); _save(p); paths.append(p)

            elif ct == "scatter":
                fig, ax = plt.subplots(figsize=(9, 4)); _base(fig, ax)
                ax.scatter(range(len(labels)), vals,
                           color=plt.cm.cool(np.linspace(0.3, 0.85, len(labels))),
                           edgecolors="#1B6CA8", s=80, linewidth=0.7)
                for i, v in enumerate(vals):
                    ax.text(i, v+mx*0.02, f"{v:,.0f}", ha="center", fontsize=7, color="#2C3E50")
                ax.set_xticks(range(len(labels)))
                ax.set_xticklabels(labels, rotation=30, fontsize=7)
                ax.yaxis.set_major_formatter(fmt)
                ax.grid(alpha=0.2, linestyle="--")
                ax.set_title(f"{y_col.replace('_',' ').title()} Scatter — {x_col.replace('_',' ').title()}",
                             fontsize=10, fontweight="bold", color="#0D1B2A")
                p = os.path.join(chart_dir, "chart_scatter.png"); _save(p); paths.append(p)

            elif ct == "histogram":
                fig, ax = plt.subplots(figsize=(9, 4)); _base(fig, ax)
                ax.hist(vals, bins=min(10, len(vals)), color="#1B6CA8", edgecolor="white", linewidth=0.7)
                ax.yaxis.set_major_formatter(fmt)
                ax.grid(axis="y", alpha=0.25, linestyle="--")
                ax.set_title(f"{y_col.replace('_',' ').title()} Distribution — Histogram",
                             fontsize=10, fontweight="bold", color="#0D1B2A")
                p = os.path.join(chart_dir, "chart_histogram.png"); _save(p); paths.append(p)

        return paths
    except Exception:
        plt.close(); return []