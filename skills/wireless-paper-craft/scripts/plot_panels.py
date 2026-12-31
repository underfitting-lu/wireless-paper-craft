#!/usr/bin/env python3
"""One shared legend and two to six panels. Use --demo or repeated --panel."""
import argparse
import math
from pathlib import Path
from statistics import NormalDist
import sys
import matplotlib
matplotlib.use("Agg")
from matplotlib import pyplot as plt, font_manager as fm
from plot_curves import STYLES, read_data
from sensing_example import allocation

def example():
    n=NormalDist()
    series=[{} for _ in range(3)]
    styles={}
    for e, idx in zip(range(2,6),(1,3,4,5)):
        key=r"$\alpha=10^{-"+str(e)+"}$"
        styles[key]=idx
        for a in series: a[key]={}
        for i in range(40,97):
            x=i/4
            snr=10**(x/10)
            pair=allocation(10**(-e),.9,snr,10)
            series[0][key][x]=n.cdf(math.sqrt(.4*snr)-n.inv_cdf(1-10**(-e)))
            series[1][key][x]=pair[0] if pair else None
            series[2][key][x]=pair[1] if pair else None
    return [(s,styles,r"Sensing SNR, $\gamma_s$ (dB)",label,sub) for s,label,sub in zip(
        series,["Detection probability","Minimum sensing share","Rate (bit/s/Hz)"],
        [r"Detection at $\eta=0.4$",r"Power required for $P_D\geq 0.9$","Maximum feasible rate"])]

def plot(args):
    if args.demo:
        panels=example()
    else:
        panels=[(*read_data(Path(file)),x,y,caption) for file,x,y,caption in args.panel]
    if len(panels) not in range(2,7):
        raise ValueError("Provide two to six panels")
    cols=args.cols or (3 if len(panels) in (3,6) else 2)
    if len(panels)%cols:
        raise ValueError("Use two, three, four or six panels with complete rows")
    rows=len(panels)//cols
    if not (set(args.log_y+args.points+args.step) <= set(range(1,len(panels)+1))) or set(args.step)&set(args.points):
        raise ValueError("Use valid 1-based panels and distinct points and step selections.")
    if args.font_file:
        fm.fontManager.addfont(str(args.font_file))
        font=fm.FontProperties(fname=str(args.font_file)).get_name()
    else:
        font="Times New Roman"
        try: fm.findfont(font,fallback_to_default=False)
        except ValueError: font="STIXGeneral"
    if args.strict_font and font.lower()!="times new roman":
        raise ValueError("Please supply Times New Roman with --font-file.")
    if font!="Times New Roman":
        print("Alternative typeface:",font,file=sys.stderr)
    plt.rcParams.update({"font.family":font,"mathtext.fontset":"stix","pdf.fonttype":42,
        "ps.fonttype":42,"svg.fonttype":"path","axes.linewidth":.62,"font.size":8.3,
        "axes.labelsize":9.35,"legend.fontsize":8.7,"xtick.direction":"in","ytick.direction":"in",
        "xtick.top":True,"ytick.right":True,"xtick.major.size":2.8,"ytick.major.size":2.8,
        "xtick.major.pad":2.6,"ytick.major.pad":2.6,"legend.handletextpad":.46,
        "legend.columnspacing":1.1,"legend.borderpad":.27,"legend.handlelength":2.2})
    width=args.width
    legend_rows=math.ceil(len({n for a,*_ in panels for n in a})/args.legend_cols)
    legend_h=.14+.17*legend_rows
    frame_h=args.panel_height or (1.4 if cols==3 else 1.82)
    height=legend_h+rows*(frame_h+.63)+.045
    fig=plt.figure(figsize=(width,height))
    handles, assigned, owners = {},{},{}
    boxes=[]
    for j,(series,styles,xlabel,ylabel,caption) in enumerate(panels,1):
        r,c=divmod(j-1,cols)
        left=(c*width/cols+.465)/width
        bottom=(height-legend_h-r*(frame_h+.63)-frame_h)/height
        ax=fig.add_axes([left,bottom,(width/cols-.565)/width,frame_h/height])
        ax.set_axisbelow(True)
        ax.grid(True,which="major",color="#BBBDC1",linewidth=.37,linestyle=(0,(3.5,4.6)))
        kinds="points" if j in args.points else "step" if j in args.step else "line"
        if j in args.log_y: ax.set_yscale("log")
        for name,values in series.items():
            slot=styles[name]
            if assigned.setdefault(name,slot)!=slot or owners.setdefault(slot,name)!=name:
                raise ValueError("Use an explicit, consistent style ID per method across panels.")
            color,marker,ls=STYLES[slot]
            x=sorted(values)
            y=[values[k] if values[k] is not None else math.nan for k in x]
            if j in args.log_y and any(v<=0 for v in y):
                raise ValueError("Nonpositive value on a logarithmic axis")
            stride=1 if kinds=="points" else max(1,len(x)//7)
            marks=[i for i,v in enumerate(y) if math.isfinite(v) and
                (i%stride==slot%stride or i==0 or i==len(y)-1 or
                 not math.isfinite(y[i-1]) or not math.isfinite(y[i+1]))]
            line,=ax.plot(x,y,label=name,color=color,ls="none" if kinds=="points" else ls,
                lw=1.0,marker=marker,markevery=marks,ms=4.15,mew=.96,mfc="white",
                drawstyle="steps-post" if kinds=="step" else "default")
            handles.setdefault(name,line)
        ax.margins(x=.05,y=.065)
        ax.set_xlabel(xlabel,labelpad=1.8)
        ax.set_ylabel(ylabel,labelpad=2.4)
        if args.demo:
            ax.set_xlim(9.35,24.65)
            ax.set_xticks([10,12,14,16,18,20,22,24])
            if j in (1,2):ax.set_ylim(-.035,1.04)
        tag=fig.text(left+ax.get_position().width/2,bottom-.46/height,
                     f"({chr(96+j)}) {caption}",size=9.95,ha="center",va="center")
        boxes.append((ax,tag))
    legend=fig.legend(handles.values(),handles.keys(),loc="upper center",ncol=args.legend_cols,
             bbox_to_anchor=(.5,1-.018/height),borderaxespad=0,framealpha=1,edgecolor="#111111",fancybox=False)
    legend.get_frame().set_linewidth(.63)
    fig.canvas.draw()
    renderer=fig.canvas.get_renderer()
    from matplotlib.transforms import Bbox
    extents=[legend.get_window_extent(renderer)]
    for ax,tag in boxes:
        body,foot=ax.get_tightbbox(renderer),tag.get_window_extent(renderer)
        if body.overlaps(foot):
            raise ValueError("Axis and caption overlap. Shorten labels or adjust bottom padding.")
        extents.append(Bbox.union([body,foot]))
    for i,b in enumerate(extents):
        if any(b.overlaps(other) for other in extents[:i]) or b.x0<0 or b.y0<0 or b.x1>fig.bbox.x1 or b.y1>fig.bbox.y1:
            raise ValueError("Panel or legend collision. Use shorter text, fewer legend columns or more width.")
    if args.output.exists() and not args.replace: raise FileExistsError("Choose a new output or pass --replace")
    if args.output.suffix.lower() not in ('.pdf','.svg','.png'): raise ValueError("Use PDF, SVG or PNG")
    args.output.parent.mkdir(parents=True,exist_ok=True)
    fig.savefig(args.output,dpi=400,facecolor="white")
    plt.close(fig)
    print(args.output,font,len(panels),"panels")
if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    src=parser.add_mutually_exclusive_group(required=True)
    src.add_argument("--panel",metavar=("CSV","XLABEL","YLABEL","CAPTION"),nargs=4,action="append")
    src.add_argument("--demo",action="store_true",help="Analytical Gaussian sensing example")
    parser.add_argument("--width",type=float,default=516/72)
    parser.add_argument("--cols",type=int,choices=[2,3])
    parser.add_argument("--legend-cols",type=int,default=7)
    parser.add_argument("--panel-height",type=float)
    parser.add_argument("--font-file",type=Path)
    parser.add_argument("--strict-font",action="store_true")
    for flag in ("log-y","points","step"):
        parser.add_argument("--"+flag,type=int,default=[],action="append",help="1-based panel number, repeatable")
    parser.add_argument("--output",type=Path,required=True)
    parser.add_argument("--replace",action="store_true")
    opts=parser.parse_args()
    if opts.legend_cols<1: parser.error("Use a positive legend column count")
    try:plot(opts)
    except (ValueError,OSError) as exc:parser.error(str(exc))
