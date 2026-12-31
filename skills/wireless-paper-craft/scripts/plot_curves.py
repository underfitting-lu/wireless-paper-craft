#!/usr/bin/env python3
"""Draw one-column wireless results from a UTF-8 CSV. No implicit aggregation."""
import argparse
import csv
import math
from pathlib import Path
import sys

# Same family and marker assignments across single and multi-panel figures.
STYLES = [
    ("#303030", "x", (0, (5, 2.2))), ("#0071BD", "^", (0, (5, 2, 1.4, 2))),
    ("#8C4A9C", "D", (0, (1.2, 1.6))), ("#138143", "v", (0, (4, 1.8))),
    ("#B56B00", "s", (0, (5, 1.6, 1.2, 1.6))), ("#D72220", "o", "-"),
    ("#008096", "+", (0, (2, 1.8)))
]

def read_data(path):
    series, indices, owners = {}, {}, {}
    with Path(path).open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        header = reader.fieldnames or []
        if set(header) not in ({"method", "x", "y"}, {"method", "x", "y", "style"}) or len(header) != len(set(header)):
            raise ValueError("Expected method,x,y and optional style. Aggregate repetitions first.")
        explicit = "style" in header
        for i, r in enumerate(reader, 2):
            if None in r or any(v is None for v in r.values()):
                raise ValueError(f"Malformed row {i}")
            name = r["method"].strip()
            x = float(r["x"])
            y = float(r["y"]) if r["y"].strip() else None
            if not name or not math.isfinite(x) or (y is not None and not math.isfinite(y)):
                raise ValueError(f"Invalid method or number on line {i}")
            a = series.setdefault(name, {})
            if x in a:
                raise ValueError(f"Duplicate x for {name} at line {i}")
            style = int(r["style"]) if explicit else list(series).index(name)
            if not 0 <= style < len(STYLES) or indices.setdefault(name, style) != style:
                raise ValueError(f"Use one style from 0 to 6 per method. Split crowded panels. Line {i}")
            if owners.setdefault(style, name) != name:
                raise ValueError(f"Two methods share style {style}")
            a[x] = y
    if not series or any(all(v is None for v in d.values()) for d in series.values()):
        raise ValueError("Each method needs at least one valid observation.")
    names = list(series)
    for i, name in enumerate(names):
        for prev in names[:i]:
            if series[name] == series[prev]:
                print(f"Coincident series {prev} and {name}. Explain in the caption.", file=sys.stderr)
    return series, indices

def draw(opts):
    import matplotlib
    matplotlib.use("Agg")
    from matplotlib import pyplot as plt, font_manager as fm
    if opts.font_file:
        fm.fontManager.addfont(str(opts.font_file))
        font = fm.FontProperties(fname=str(opts.font_file)).get_name()
    else:
        font = opts.font
    try:
        fm.findfont(font, fallback_to_default=False)
    except ValueError:
        if opts.strict_font or opts.font_file:
            raise ValueError(f"Missing font {font}. Supply --font-file or install the requested family.") from None
        print(f"Missing font {font}. Using STIXGeneral.", file=sys.stderr)
        font = "STIXGeneral"
    if opts.strict_font and font.lower() != opts.font.lower():
        raise ValueError(f"Font file contains {font}, expected {opts.font}")
    data, styles = read_data(opts.csv)
    plt.rcParams.update({"font.family":font, "mathtext.fontset":"stix",
                         "pdf.fonttype":42, "ps.fonttype":42, "svg.fonttype":"path",
                         "axes.linewidth":.72, "axes.labelsize":9.4, "font.size":8.4,
                         "legend.fontsize":8, "legend.handlelength":2.25,
                         "xtick.direction":"in", "ytick.direction":"in",
                         "xtick.top":True, "ytick.right":True})
    fig, ax = plt.subplots(figsize=(opts.width, opts.height), layout="constrained")
    ax.set_axisbelow(True)
    ax.grid(True, which="major", color="#BBBDC1", linewidth=.4, linestyle=(0,(2.7,3.4)))
    for name, values in data.items():
        color, marker, line = STYLES[styles[name]]
        x = sorted(values)
        y = [values[k] if values[k] is not None else math.nan for k in x]
        if (opts.log_x and min(x) <= 0) or (opts.log_y and any(z <= 0 for z in y)):
            raise ValueError("Log axis cannot display nonpositive observations.")
        points = opts.kind=="points"
        stride = 1 if points else max(1, len(x)//7)
        marks = [i for i, v in enumerate(y) if math.isfinite(v) and
                 (i%stride == styles[name]%stride or i==0 or not math.isfinite(y[i-1])
                  or i==len(y)-1 or not math.isfinite(y[i+1]))]
        ax.plot(x,y,label=name,color=color,ls="none" if points else line, lw=1.0,
                marker=marker,markevery=marks,ms=4.1,mew=.95,mfc="white",
                drawstyle="steps-post" if opts.kind=="step" else "default")
    ax.set_xlabel(opts.x_label)
    ax.set_ylabel(opts.y_label)
    if opts.log_x: ax.set_xscale("log")
    if opts.log_y: ax.set_yscale("log")
    ax.margins(x=.035,y=.07)
    if opts.legend=="above":
        legend=ax.legend(loc="lower center",bbox_to_anchor=(.5,1.01),
                         ncol=min(2,len(data)),borderaxespad=0,frameon=True,fancybox=False,framealpha=1,edgecolor="#111111")
    else:
        legend=ax.legend(loc=opts.legend,frameon=True,fancybox=False,edgecolor="#A7ADB3",framealpha=1)
    fig.canvas.draw()
    if not fig.bbox.contains(*legend.get_window_extent().get_points()[0]) or not fig.bbox.contains(*legend.get_window_extent().get_points()[1]):
        raise ValueError("Legend outside the figure. Shorten names, widen the panel or split method families.")
    if opts.output.suffix.lower() not in (".pdf",".svg",".png"):
        raise ValueError("Specify an output ending in .pdf, .svg or .png")
    if opts.output.exists() and not opts.replace:
        raise FileExistsError("Output exists. Use --replace only for a regenerated figure.")
    opts.output.parent.mkdir(parents=True,exist_ok=True)
    fig.savefig(opts.output,dpi=400,facecolor="white")
    plt.close(fig)
    print(f"{opts.output} | {font} | {len(data)} series")

def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("csv",type=Path)
    cli.add_argument("--output",type=Path,required=True)
    cli.add_argument("--x-label",required=True)
    cli.add_argument("--y-label",required=True)
    cli.add_argument("--width",type=float,default=3.5,help="Final width in inches")
    cli.add_argument("--height",type=float,default=2.4,help="Final height in inches")
    cli.add_argument("--legend",default="above",choices=["above","best","lower left","lower right","upper left","upper right"])
    cli.add_argument("--kind",default="line",choices=["line","step","points"])
    cli.add_argument("--font",default="Times New Roman")
    cli.add_argument("--font-file",type=Path)
    for f in ("strict-font","log-x","log-y","replace"):
        cli.add_argument("--"+f,action="store_true")
    try:
        draw(cli.parse_args())
    except (ValueError, OSError) as error:
        cli.error(str(error))
if __name__=="__main__":
    main()
