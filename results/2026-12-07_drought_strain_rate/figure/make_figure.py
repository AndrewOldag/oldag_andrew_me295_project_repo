"""Paper figure, one column (task c038). Bokeh only. Reads panel_a.csv and panel_b.csv next to this file and writes
drought_strain_rate.svg and drought_strain_rate.png (3.5 in wide at 300 px/in).

  python make_figure.py [figure folder]

Needs bokeh, selenium and a headless Edge or Chrome (selenium manager fetches the driver).
"""
import csv
import sys
from pathlib import Path

from bokeh.core.properties import value
from bokeh import io
from bokeh.layouts import column, gridplot
from bokeh.resources import CDN
from bokeh.models import ColumnDataSource, Span, Title, Whisker

HERE = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent
CONTROL, MANNITOL = "#2a78d6", "#eb6834"          # categorical slots 1 and 2 of the reference palette
INK, MUTED = "#0b0b0b", "#52514e"
W = 509                                             # px; with the 8 px page margins 525 px, at scale 2 1050 px = 3.5 in
FONT = "Arial"


def rows(name):
    return list(csv.DictReader(open(HERE / name)))


def num(x):
    return float(x) if x not in ("", None) else float("nan")


def style(p, xlabel, ylabel):
    p.toolbar_location = None
    p.background_fill_color = p.border_fill_color = "white"
    p.outline_line_color = None
    for ax in (p.xaxis, p.yaxis):
        ax.axis_label_text_font = ax.major_label_text_font = FONT
        ax.axis_label_text_font_style = "normal"
        ax.axis_label_text_font_size = "10pt"
        ax.major_label_text_font_size = "9pt"
        ax.axis_label_text_color = ax.major_label_text_color = INK
        ax.axis_line_color = ax.major_tick_line_color = MUTED
        ax.minor_tick_line_color = None
    p.xaxis.axis_label, p.yaxis.axis_label = xlabel, ylabel
    p.xgrid.grid_line_color = None
    p.ygrid.grid_line_color = "#e6e5e0"
    p.output_backend = "svg"
    return p


def panel_a():
    from bokeh.plotting import figure
    d = rows("panel_a.csv")
    p = style(figure(width=W, height=260, x_range=(-0.5, 23.5)), "window start (h)",
              "peak strain-rate position c (µm)")
    for st, dash, width in (("A", "solid", 2), ("B", "dashed", 1.5)):
        r = [x for x in d if x["set"] == st]
        for lab, col in (("treated", MANNITOL), ("reference", CONTROL)):
            src = ColumnDataSource(dict(t=[num(x["bin_h"]) for x in r], m=[num(x[f"mean_{lab}"]) for x in r],
                                        lo=[num(x[f"lo_{lab}"]) for x in r], hi=[num(x[f"hi_{lab}"]) for x in r]))
            if st == "A":
                p.varea(x="t", y1="lo", y2="hi", source=src, fill_color=col, fill_alpha=0.18)
            p.line(x="t", y="m", source=src, line_color=col, line_width=width, line_dash=dash)
            if st == "A":
                p.scatter(x="t", y="m", source=src, size=5, fill_color=col, line_color="white", line_width=1)
    last = [x for x in d if x["set"] == "A"][-1]
    p.text(x=[23.3, 23.3], y=[num(last["mean_reference"]) + 18, num(last["mean_treated"]) - 18],
           text=["control", "mannitol"], text_align="right", text_baseline="middle",
           text_font=value(FONT), text_font_size="9pt", text_color=INK)
    p.add_layout(Title(text="a   drought trials; solid with 95 % CI: accepted windows (A); dashed: all windows (B)",
                       text_font=FONT, text_font_size="9pt", text_font_style="normal", text_color=INK), "above")
    return p


PARAMS = [("c", "c (µm)"), ("peak", "peak rate (%/h)"), ("a", "velocity a (µm/h)"),
          ("zone", "zone 1/b (µm)")]


def panel_b():
    from bokeh.plotting import figure
    d = rows("panel_b.csv")
    figs = []
    for k, (param, label) in enumerate(PARAMS):
        r = {x["set"]: x for x in d if x["param"] == param}
        src = ColumnDataSource(dict(s=["A", "B"], m=[num(r[s]["diff"]) for s in "AB"],
                                    lo=[num(r[s]["lo"]) for s in "AB"], hi=[num(r[s]["hi"]) for s in "AB"]))
        lo = min(min(src.data["lo"]), 0.0)
        hi = max(max(src.data["hi"]), 0.0)
        pad = 0.12 * (hi - lo)
        p = style(figure(width=W // 4 + (12 if k == 0 else -4), height=200, x_range=["A", "B"],
                         y_range=(lo - pad, hi + pad)), "", "")
        p.title.text = label
        p.title.text_font, p.title.text_font_size, p.title.text_font_style = FONT, "8pt", "normal"
        p.add_layout(Span(location=0, dimension="width", line_color=MUTED, line_width=1))
        p.add_layout(Whisker(base="s", lower="lo", upper="hi", source=src, line_color=INK, line_width=1.5,
                             upper_head=None, lower_head=None))
        p.scatter(x="s", y="m", source=src, size=8, fill_color=MANNITOL, line_color=INK, line_width=1)
        p.yaxis.major_label_text_font_size = "8pt"
        figs.append(p)
    g = gridplot([figs], toolbar_location=None, merge_tools=False)
    head = figure(width=W, height=24, toolbar_location=None, outline_line_color=None, x_range=(0, 1), y_range=(0, 1))
    head.axis.visible = False
    head.grid.visible = False
    head.output_backend = "svg"
    head.text(x=[0.01], y=[0.5], text=["b   mannitol minus control, root means, 95 % bootstrap CI; A accepted, B all"],
              text_font=value(FONT), text_font_size="9pt", text_baseline="middle", text_color=INK)
    return column(head, g)


def driver():
    """Headless Edge; MSEDGEDRIVER names a driver binary where selenium manager cannot fetch one."""
    import os
    from selenium import webdriver
    from selenium.webdriver.edge.service import Service
    try:
        o = webdriver.EdgeOptions()
        o.add_argument("--headless=new")
        exe = os.environ.get("MSEDGEDRIVER")
        return webdriver.Edge(options=o, service=Service(exe) if exe else None)
    except Exception:
        o = webdriver.ChromeOptions()
        o.add_argument("--headless=new")
        return webdriver.Chrome(options=o)


def main():
    """Without a webdriver: writes drought_strain_rate.html only; the PNG then comes from a headless browser
    screenshot of it (README)."""
    fig = column(panel_a(), panel_b())
    io.save(fig, filename=str(HERE / "drought_strain_rate.html"), resources=CDN, title="drought strain rate (c038)")
    try:
        wd = driver()
    except Exception as e:
        print(f"no webdriver ({type(e).__name__}); wrote drought_strain_rate.html only")
        return
    try:
        io.export_png(fig, filename=str(HERE / "drought_strain_rate.png"), webdriver=wd, scale_factor=2)
        io.export_svg(fig, filename=str(HERE / "drought_strain_rate.svg"), webdriver=wd)
    finally:
        wd.quit()


if __name__ == "__main__":
    main()
