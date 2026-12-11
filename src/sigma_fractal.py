#!/usr/bin/env python3
"""Executable Sierpiński-carpet reference for SIGMA-FRACTAL.

The construction is exact on an integer 3-adic grid. A cell survives iff no
base-3 digit position has x_digit == y_digit == 1.
"""
from __future__ import annotations
import argparse, json, math

def validate_depth(depth:int)->None:
    if isinstance(depth,bool) or not isinstance(depth,int):
        raise TypeError("depth must be an integer")
    if depth<0 or depth>6:
        raise ValueError("depth must be between 0 and 6")

def occupied_cells(depth:int):
    validate_depth(depth)
    n=3**depth
    out=[]
    for y in range(n):
        for x in range(n):
            a,b=x,y
            keep=True
            for _ in range(depth):
                if a%3==1 and b%3==1:
                    keep=False;break
                a//=3;b//=3
            if keep:out.append((x,y))
    return out

def exact_box_counts(depth:int):
    """Return exact aligned counts N(epsilon=3^-k)=8^k, k=0..depth."""
    validate_depth(depth)
    return [{"k":k,"epsilon":3.0**(-k),"boxes":8**k} for k in range(depth+1)]

def measured_box_counts(depth:int):
    """Count occupied aligned boxes from actual generated cells."""
    return _measure_cells(occupied_cells(depth), depth)


def _measure_cells(cells, depth):
    rows = []
    for k in range(depth + 1):
        stride = 3 ** (depth - k)
        boxes = len({(x // stride, y // stride) for x, y in cells})
        rows.append({"k": k, "epsilon": 3.0 ** (-k), "boxes": boxes})
    return rows

def box_dimension(depth:int):
    validate_depth(depth)
    if depth==0:return None
    return _fit_dimension(measured_box_counts(depth))


def _fit_dimension(rows):
    xs=[math.log(1/r["epsilon"]) for r in rows]
    ys=[math.log(r["boxes"]) for r in rows]
    xm=sum(xs)/len(xs);ym=sum(ys)/len(ys)
    den=sum((x-xm)**2 for x in xs)
    if den==0:raise ValueError("insufficient measured scales")
    return sum((x-xm)*(y-ym) for x,y in zip(xs,ys))/den

def summary(depth:int):
    cells=occupied_cells(depth)
    measured = _measure_cells(cells, depth)
    return {
        "model":"Sierpinski carpet exact integer-grid reference",
        "depth":depth,
        "grid_side":3**depth,
        "occupied_cells":len(cells),
        "expected_cells":8**depth,
        "exact_box_counts":exact_box_counts(depth),
        "measured_box_counts":measured,
        "estimated_dimension":_fit_dimension(measured) if depth else None,
        "analytic_dimension":math.log(8)/math.log(3),
        "scope":"finite aligned construction; not a claim about unrelated SIGMA trajectories",
    }

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--depth",type=int,default=4)
    p.add_argument("--json",action="store_true")
    a=p.parse_args()
    s=summary(a.depth)
    print(json.dumps(s,indent=2) if a.json else s)

if __name__=="__main__":main()
