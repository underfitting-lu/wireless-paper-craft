#!/usr/bin/env python3
"""Write an analytical example. The rows are not observations or benchmark results."""
from statistics import NormalDist
from pathlib import Path
from math import log2
import argparse
import csv

def allocation(false_alarm, detection, gamma_s, gamma_c):
    """Return the optimal sensing share and rate, or None if infeasible. Linear SNRs."""
    if not (0 < false_alarm < detection < 1 and gamma_s > 0 and gamma_c > 0):
        raise ValueError("Invalid operating point")
    n=NormalDist()
    share=(n.inv_cdf(1-false_alarm)-n.inv_cdf(1-detection))**2 / gamma_s
    if share>1:
        return None
    return share, log2(1+(1-share)*gamma_c)

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output",type=Path)
    out=parser.parse_args().output
    out.parent.mkdir(exist_ok=True,parents=True)
    with out.open("x",encoding="utf-8",newline="") as f:
        writer=csv.writer(f,lineterminator="\n")
        writer.writerow(["method","x","y","style"])
        for i in range(4):
            exponent=2+i
            for k in range(40,97):
                db=k/4
                r=allocation(10**(-exponent),.9,10**(db/10),10)
                writer.writerow([r"$\alpha=10^{-"+str(exponent)+"}$",db,
                                 "" if r is None else f"{r[1]:.10f}",(1,3,4,5)[i]])
