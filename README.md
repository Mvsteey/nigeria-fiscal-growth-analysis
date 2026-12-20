# Nigeria's fuel subsidy removal: fiscal sustainability and economic growth

**Mustapha Bunu Mustapha** · MSc Strategic Corporate Finance, HSE University · Advanced Macroeconomics course research, December 2026

Can Nigeria combine public debt-ratio stabilisation with investment-led growth after removing fuel subsidies? This project extends standard debt dynamics and the Solow growth model, and uses an alternative AK growth benchmark to examine the fiscal and investment requirements behind the government's approximately 7% average annual growth ambition.

> **Scope:** This is a student research project, not a journal publication, official forecast, causal impact evaluation or investment recommendation. It uses the June 2026 IMF baseline and PWT 11.0 historical data; the baseline predates the October policy announcement. Forecasts are not realised outcomes.

[Read the original course essay (PDF)](course-essay.pdf) · [Data and source register](SOURCES.md) · [Numerical results](benchmarks.json)

## Main findings

| Finding | Evidence | Interpretation |
|---|---|---|
| Projected gross public debt falls from 36.1% to 35.4% of GDP | IMF June 2026 baseline; own simplified accounting | The favourable interest–growth coefficient (−0.0876) depends heavily on nominal growth. GDP-deflator inflation is 15.2%, against 4.1% real growth. This margin can narrow with disinflation. |
| Private investment changes from 14.5% to 14.6% of GDP | 2025 IMF estimate and 2026 projection | The intended private-capital transition is demanding; the June forecast cannot establish whether the later policy strategy succeeded. |
| Public investment accounts for 96.8% of the projected investment-ratio increase | Own calculation: 3.0/3.1 percentage points | This is a share of the investment-ratio change, not a contribution to GDP growth. |
| Required AK productivity parameter is 0.4722 versus historical physical Y/K of 0.1134 | Conditional model calculation using the 20.3% projected investment ratio and 2.82% physical depreciation | The required parameter is 4.16 times the historical physical-capital comparator. This is not an estimate of broad-capital productivity or a forecast. |
| Solow benchmarks imply initial aggregate continuous growth of 1.91%, 3.00% and 4.64% | Historical parameters, alternative capital share, and zero technology-growth sensitivity | Conditional transitional growth results; these are neither forecasts nor upper bounds. |

## Selected figures

![Investment composition: the increase is projected to be predominantly public](02-investment-composition.png)

![Simplified decomposition of the projected debt-ratio change](01-debt-dynamics.png)

![Illustrative AK productivity requirement relative to the historical physical-capital ratio](03-ak-benchmark.png)

## Analytical contribution

Let potential reform savings be b, their realised share ρ, available resources R = ρb, and current-spending share ω. Debt reduction and additional public investment require minimum resources F and H, respectively. Under the model's fixed parameters, nonnegative allocations, positive public investment efficiency, and no minimum reserve allocation, a joint allocation exists if and only if

**F + H ≤ (1 − ω)ρb.**

![Symbolic joint fiscal-growth feasibility diagram](04-joint-feasibility.png)

This is a one-period feasibility condition linking the debt identity with the alternative AK technology. Solow provides the distinct transitional-growth interpretation, rather than a simultaneous production technology. The region is symbolic because the fiscal counterfactual, realisation rate, investment efficiency and broad-capital parameters are not identified. The model does not establish that the real economy has satisfied the condition or isolate the causal effect of subsidy removal.

The policy implication is conditional: realised fiscal resources, productive private investment and effective capital formation matter more than the headline removal of subsidies alone. The 7% ambition is demanding under the benchmarks, not necessarily unattainable.

## Reproduce the results

Python 3.10+ and the listed plotting dependencies are sufficient. From this repository:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python analysis.py
python -m unittest -v test_analysis
```

The script reconstructs the numerical calculations from the cited inputs and redraws four figures for the public portfolio. It is not the original research notebook. The compact input register contains only the data points used in the published checks; it does not redistribute the full IMF, Reuters or PWT source files.

- `inputs.json`: source values, vintage and illustrative assumptions
- `analysis.py`: debt, investment, Solow and AK calculations; chart generation
- `benchmarks.json`: computed output
- `test_analysis.py`: arithmetic and reconciliation checks
- `01-debt-dynamics.png` through `04-joint-feasibility.png`: four publication-ready charts
- `course-essay.pdf`: submitted course essay

## Research integrity

The course permitted critical AI use. AI assistance was used in developing and editing the analysis and in preparing this reproduction package; source checking, economics interpretation and the limits of the results remain essential. The original course essay is preserved as submitted, without any retrospective change to its results. External source documents are cited rather than republished.
