"""Reproduce the numerical results and public graphics from the December 2026 course essay."""
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def compute(data):
    f = data["fiscal"]
    p = data["pwt_11"]
    a = data["assumptions"]
    inv = {row["year"]: row for row in data["investment"]}
    s0, s1 = inv[2025]["total_pct"]/100, inv[2026]["total_pct"]/100
    lam = (f["interest_2026_pct"]/100 - f["nominal_growth_2026_pct"]/100)/(1+f["nominal_growth_2026_pct"]/100)
    effect = lam*f["debt_2025_pct_gdp"]
    net = f["debt_2026_pct_gdp"]-f["debt_2025_pct_gdp"]
    residual = net-effect-f["primary_deficit_2026_pct_gdp"]
    alpha = 1-p["labsh_2023"]
    years = p["end_year"]-p["start_year"]
    n = math.log(p["emp_2023"]/p["emp_2013"])/years
    q = math.log(p["rtfpna_2023"]/p["rtfpna_2013"])/years
    delta = p["delta_2023"]
    target = math.log1p(a["target_annual_compound_growth_pct"]/100)
    b_min = (target+delta)/s1
    historical_b = p["rgdpna_2023"]/p["rnna_2023"]
    def solow(capital_share, g):
        d = n+g+delta
        elasticity = capital_share/(1-capital_share)
        bonus = capital_share*d*(s1/s0-1)
        return {"capital_share": capital_share, "technology_growth": g,
                "investment_elasticity": elasticity,
                "steady_state_output_gain_pct": 100*math.expm1(elasticity*math.log(s1/s0)),
                "convergence_rate_pct": 100*(1-capital_share)*d,
                "initial_transition_bonus_pp": 100*bonus,
                "initial_aggregate_growth_continuous_pct": 100*(n+g+bonus)}
    alt = a["alternative_capital_share"]
    return {
        "debt": {"lambda": lam, "interest_growth_pp": effect, "primary_deficit_pp": f["primary_deficit_2026_pct_gdp"], "implied_residual_pp": residual, "net_change_pp": net},
        "investment": {"public_share_of_investment_ratio_increase_pct": 100*(inv[2026]["public_pct"]-inv[2025]["public_pct"])/(inv[2026]["total_pct"]-inv[2025]["total_pct"])},
        "pwt": {"capital_share": alpha, "employment_log_growth_pct": 100*n, "tfp_log_growth_pct": 100*q, "physical_depreciation_pct": 100*delta},
        "ak": {"target_continuous_pct": 100*target, "required_B": b_min, "historical_physical_output_capital_ratio": historical_b, "multiple": b_min/historical_b},
        "solow": {"historical": solow(alpha, q/(1-alpha)), "alternative_capital_share": solow(alt, q/(1-alt)), "zero_technology_growth": solow(alpha, 0)}
    }

def render(data, r):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.ticker import MultipleLocator
    import numpy as np
    out = ROOT
    navy, teal, amber, grey = "#17344B", "#007D79", "#C67D26", "#64748B"
    plt.rcParams.update({"font.family":"DejaVu Sans","font.size":12,"axes.spines.top":False,
        "axes.spines.right":False,"axes.spines.left":False,"axes.edgecolor":"#CCD5DB",
        "xtick.color":navy,"ytick.color":navy,"text.color":navy,"axes.labelcolor":navy,"figure.facecolor":"white"})
    def chart(title, subtitle, note):
        fig, ax = plt.subplots(figsize=(11,6.2))
        fig.subplots_adjust(left=.12,right=.94,bottom=.20,top=.75)
        fig.text(.07,.93,title,fontsize=23,fontweight="bold",va="top")
        fig.text(.07,.854,subtitle,fontsize=13,color=grey,va="top")
        fig.text(.07,.065,note,fontsize=9,color=grey,va="bottom",linespacing=1.5)
        ax.set_axisbelow(True); ax.grid(axis="y",color="#E3E9ED",linewidth=.7)
        ax.tick_params(length=0)
        return fig,ax
    def save(fig,name):
        fig.savefig(out/(name+".png"),dpi=180,facecolor="white")
        plt.close(fig)
    # Debt waterfall: separate stock-flow residual from IMF decomposition.
    fig,ax=chart("Debt ratio projected to fall, but the margin is fragile",
                 "Nigeria | 2026 projected debt-ratio change (percentage points of GDP)",
                 "Source: IMF June 2026 Article IV, Figure 4 (p. 52); own simplified decomposition.\nResidual is inferred from rounded inputs and differs from the IMF's published residual.")
    vals=[r["debt"][k] for k in ("interest_growth_pp","primary_deficit_pp","implied_residual_pp")]
    cumul=0
    for i,v in enumerate(vals):
        ax.bar(i,abs(v),bottom=min(cumul,cumul+v),width=.58,color=teal if v<0 else amber)
        if i<2: ax.plot([i+.29,i+1-.29],[cumul+v]*2,color=grey,ls="--",lw=1)
        cumul+=v
        # place labels inside tall bars, above small bars
        y=min(cumul-v,cumul)+abs(v)/2
        ax.text(i,y,f"{v:+.2f}",ha="center",va="center",color="white",fontweight="bold")
    net=r["debt"]["net_change_pp"]
    ax.bar(3,abs(net),bottom=net,width=.58,color=navy)
    ax.text(3,net/2,f"{net:+.2f}",ha="center",va="center",color="white",fontweight="bold")
    ax.axhline(0,color=navy,lw=1)
    ax.set_xticks(range(4),["Interest–growth\neffect","Primary\ndeficit","Implied\nresidual","Net\nchange"])
    ax.set_ylim(-3.65,.18); ax.yaxis.set_major_locator(MultipleLocator(1))
    save(fig,"01-debt-dynamics")
    # Investment series: estimate and forecasts distinctly marked.
    fig,ax=chart("Public investment drives the projected increase",
                 "Domestic investment as a share of GDP | 2025 estimate to 2026 projection",
                 "Source: IMF June 2026 Article IV, Table 1 (p. 27). Public investment accounts for 96.8% of the 3.1 pp rise.\nThis is the share of the investment-ratio change, not a contribution to GDP growth.")
    rows=[row for row in data["investment"] if row["year"] in (2025,2026)]
    for i,row in enumerate(rows):
        private,public=row["private_pct"],row["public_pct"]
        ax.bar(i,private,width=.48,color=navy)
        ax.bar(i,public,width=.48,bottom=private,color=teal)
        ax.text(i,private/2,f"Private  {private:.1f}%",ha="center",va="center",color="white",fontweight="bold")
        ax.text(i,private+public/2,f"Public  {public:.1f}%",ha="center",va="center",color="white",fontweight="bold")
        ax.text(i,private+public+.35,f"{row['total_pct']:.1f}%",ha="center",fontweight="bold",fontsize=15)
    ax.set_xticks([0,1],["2025 estimate","2026 projection"]); ax.set_xlim(-.65,1.65); ax.set_ylim(0,23)
    ax.set_ylabel("% of GDP")
    save(fig,"02-investment-composition")
    # AK comparison (not forecasts).
    fig,ax=chart("The 7% ambition implies a demanding AK benchmark",
                 "Output–capital ratio, annual units | illustrative full-efficiency assumption",
                 "Sources: PWT 11.0, Nigeria 2023 (rgdpna/rnna and delta); IMF June 2026 projected investment rate: 20.3%.\nHistorical physical output–capital ratio is a comparator, not an estimate of broad-capital productivity.")
    ak=r["ak"]; values=[ak["historical_physical_output_capital_ratio"],ak["required_B"]]
    ax.barh([0,1],values,color=[navy,teal],height=.52)
    ax.set_yticks([0,1],["Historical physical Y/K","Required B (AK)"])
    ax.invert_yaxis(); ax.set_xlim(0,.61); ax.grid(axis="x",color="#E3E9ED"); ax.grid(axis="y",visible=False)
    for i,v in enumerate(values): ax.text(v+.012,i,f"{v:.4f}",va="center",fontweight="bold",fontsize=15)
    ax.text(.37,0,f"{ak['multiple']:.2f}×\nrequired / historical",ha="center",va="center",color=teal,fontweight="bold",fontsize=18)
    ax.set_xlabel("Annual output–capital ratio")
    fig.subplots_adjust(left=.29)
    save(fig,"03-ak-benchmark")
    # Purely symbolic feasibility geometry: coordinates illustrative, no numerical scale.
    fig,ax=chart("Fiscal space constrains debt reduction and investment",
                 "Integrated feasibility framework | symbolic, not calibrated for Nigeria",
                 "Own theoretical derivation. R = realised reform resources; F = minimum debt reduction; H = minimum additional public investment.\nJoint feasibility: F + H ≤ (1 − ω)R, where ω is the current-spending share. Geometry is illustrative only.")
    cap=1; F=.31; H=.28
    ax.fill([0,cap,0],[0,0,cap],color="#EAF0F3")
    ax.fill([F,cap-H,F],[H,H,cap-F],color="#ACE2DB")
    ax.plot([0,cap],[cap,0],color=navy,lw=2.2)
    ax.plot([F,F],[0,cap-F],ls="--",color=grey); ax.plot([0,cap-H],[H,H],ls="--",color=grey)
    ax.scatter([F],[H],c=teal,s=65,zorder=3)
    ax.annotate("(F, H)",(F,H),xytext=(9,9),textcoords="offset points",fontweight="bold")
    ax.text(.44,.365,"Jointly\nfeasible",ha="center",fontweight="bold",color=teal)
    ax.text(.72,.74,"Beyond available\nresources",ha="center",color=grey)
    ax.text(.12,.10,"Objectives\nnot met",ha="center",color=grey)
    ax.set_xticks([0,F,cap],["0","F","(1 − ω)R"])
    ax.set_yticks([H,cap],["H","(1 − ω)R"])
    ax.set(xlim=(0,1.03),ylim=(0,1.03),xlabel="Debt reduction (ψR)",ylabel="Additional public investment (θR)")
    ax.grid(visible=False)
    save(fig,"04-joint-feasibility")

def main():
    data=json.loads((ROOT/"inputs.json").read_text())
    r=compute(data)
    (ROOT/"benchmarks.json").write_text(json.dumps(r,indent=2)+"\n")
    render(data,r)
    print("Reproduced debt, investment, Solow and AK results and four figures.")
if __name__=="__main__":
    main()
