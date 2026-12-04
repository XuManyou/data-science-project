"""Reproduce the Census-only portion of the team semester project."""
import csv
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent
DATA = ROOT
IMAGES = ROOT
NAMES = {"87":"Vehicles", "84":"Machinery", "85":"Electrical machinery",
         "73":"Iron or steel articles", "76":"Aluminium", "61":"Knitted apparel",
         "94":"Furniture and lighting", "90":"Optical/medical instruments",
         "62":"Other apparel", "39":"Plastics"}
MAP = {"Customs Value (Cons) ($US)":"imports",
       "Dutiable Value ($US)":"dutiable", "Calculated Duty($US)":"duty"}

def main():
    IMAGES.mkdir(exist_ok=True)
    with (DATA / "census_usa_trade_imports.csv").open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f))
    assert len({r[0] for r in rows[1:]}) == len(rows)-1
    assert len({len(r) for r in rows[1:]}) == 1
    df = pd.DataFrame({r[0]:r[1:] for r in rows[1:]}).rename(columns=MAP)
    for k,v in {"Country":"World Total","District":"All Districts","CountrySubCode":"All Country Subcodes","RateProvision":"All Rate Provisions"}.items():
        assert df[k].eq(v).all()
    df["chapter"] = df.Commodity.str.extract(r"^(\d{2})\s", expand=False)
    measures = list(MAP.values())
    for c in measures:
        df[c] = pd.to_numeric(df[c].str.replace(",", "", regex=False))
        assert df[c].notna().all() and df[c].ge(0).all()
    assert not df.duplicated(["chapter","Time"]).any()
    ytd = df[df.Time.eq("2026 through August")].set_index("chapter").sort_index()
    monthly = df[~df.Time.eq("2026 through August")]
    assert len(ytd)==98 and monthly.groupby("chapter").size().eq(8).all()
    assert monthly.groupby("chapter")[measures].sum().sort_index().equals(ytd[measures])
    a = ytd.loc[ytd.index.to_series().between("01","97") & (ytd.index!="77")].copy()
    assert len(a)==96 and a.dutiable.le(a.imports).all()
    a["burden"] = 100*a.duty/a.imports.where(a.imports>0)
    a["dutiable_share"] = 100*a.dutiable/a.imports.where(a.imports>0)
    a["duty_share"] = 100*a.duty/a.duty.sum()
    assert np.isclose(a.duty_share.sum(),100)
    top = a.sort_values("duty",ascending=False).head(10)
    summary = {"included_chapters":len(a),"imports_usd":int(a.imports.sum()),"duty_usd":int(a.duty.sum()),"overall_burden_pct":100*a.duty.sum()/a.imports.sum(),"top10_duty_share_pct":float(top.duty_share.sum())}
    print(json.dumps(summary,indent=2))
    print(top[["imports","duty","burden","duty_share"]].to_string())
    (DATA/"results_summary.json").write_text(json.dumps(summary,indent=2))
    a[["imports","dutiable","duty","burden","dutiable_share","duty_share"]].to_csv(DATA/"chapter_results.csv")
    plt.rcParams.update({"font.size":11,"axes.spines.top":False,"axes.spines.right":False})
    fig,ax=plt.subplots(figsize=(10,5.9),layout="constrained")
    bars=top.iloc[::-1]
    ax.barh([f"HS {k} {NAMES.get(k,k)}" for k in bars.index],bars.duty/1e9,color="#006b63")
    ax.bar_label(ax.containers[0],fmt="%.1f",padding=3)
    ax.set_xlim(0,top.duty.max()/1e9*1.18)
    ax.set_xlabel("Calculated duty (USD billions)")
    ax.set_title("Ten largest calculated duty amounts | Jan–Aug 2026")
    fig.savefig(IMAGES/"top_duties.png",dpi=160); plt.close(fig)
    fig,ax=plt.subplots(figsize=(10,6),layout="constrained")
    v=a[a.imports.gt(0)]
    ax.scatter(v.imports/1e9,v.burden,s=18+v.duty/v.duty.max()*300,alpha=.6,color="#819998")
    focus=top.head(5)
    ax.scatter(focus.imports/1e9,focus.burden,s=18+focus.duty/v.duty.max()*300,color="#006b63")
    for i,(k,row) in enumerate(focus.iterrows()):
        ax.annotate("HS "+k,(row.imports/1e9,row.burden),xytext=(6,9 if i%2==0 else -12),textcoords="offset points")
    ax.set_xscale("log"); ax.set_xlabel("Imports for consumption (USD billions, log scale)")
    ax.set_ylabel("Calculated duty / import value (%)")
    ax.set_title("Import scale and calculated duty burden | Jan–Aug 2026")
    fig.savefig(IMAGES/"scale_and_burden.png",dpi=160);plt.close(fig)

if __name__=="__main__":
    main()
