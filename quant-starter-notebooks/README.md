# Quant Starter Notebooks — Phase 0

Twenty executed Jupyter notebooks for Owen's quant trading / financial engineering
curriculum (zero-to-expert track, lessons from Jan 5, 2027). Built Dec 19, 2026.
All data is **seeded synthetic** (labelled in each notebook) so everything runs
offline and reproducibly — no credentials, no real-money trading. Each notebook
notes where a public feed (Binance klines/depth, index history) can replace the
synthetic series.

## The first four (after Andrea Ligonie, reel DhA8CmhB8u9)

| Notebook | What it builds | Curriculum link |
|---|---|---|
| `portfolio_optimiser.ipynb` | Mean-variance efficient frontier, max-Sharpe & min-variance portfolios | Portfolio construction; covariance inputs reused in stat-arb/risk |
| `backtester.ipynb` | Vectorised MA-crossover backtest, Sharpe/max-DD, explicit lookahead-bias avoidance via `shift(1)` | Reusable infrastructure for every strategy phase |
| `python_for_finance.ipynb` | Log returns, annualised/rolling vol, correlation heatmap | Descriptive toolkit feeding optimiser + risk throttle |
| `monte_carlo_simulator.ipynb` | 10,000 GBM paths, outcome percentiles, 95% VaR | Pricing core + risk language |

## Three more (after Rational Edge @rational_edge, reel Dg94PNrC2Cw)

"Don't build a trading bot yet. Build these 3 projects first." His reported
findings (BTC liquidity corr 0.90 / 7.3% at 14:00 UTC; ETH impact exponent
0.72 vs square-root 0.50; S&P vol-target exposure 10.2%–150%, vol 19.2%→11.0%)
are **his, on his data** — these notebooks reproduce the methods on synthetic
data and label results as method checks, not market claims.

| Notebook | Method | Curriculum link |
|---|---|---|
| `liquidity_map.ipynb` | Hourly volume share vs realised vol profile + correlation | Market microstructure; intraday session features |
| `impact_curve.ipynb` | Walk a limit order book, slippage vs size, power-law fit vs square-root rule | Microstructure/execution; strategy capacity |
| `risk_throttle.ipynb` | Volatility targeting (exposure capped 10%–150%), realised vol before/after, no-costs caveat | Risk phase; pairs with Monte Carlo VaR |

## Backtest skepticism (after QuantStack @quantstackai, reel DgEJqESMJXZ)

Their claimed out-of-sample stats for a 12-algo Nasdaq-futures stack (Sharpe
4.01, Calmar 10.1, win rate 76%, profit factor 2.14; single 70/30 split, no
costs or trial count disclosed) are **their claims, not verified** — this
notebook manufactures numbers like them from pure noise and teaches the defenses.

| Notebook | Method | Curriculum link |
|---|---|---|
| `backtest_overfitting_teardown.ipynb` | Multiple-testing inflation, selection leakage in a 70/30 split (leaked 12-algo noise stack prints OOS Sharpe ≈ 4.5; honest/walk-forward ≈ 0), deflated Sharpe ratio vs trial count, cost decay, due-diligence checklist | Validation & risk phases; skepticism pointed at every backtest, starting with our own |

## Hypothesis testing (after QuantFinanceToGo @quantfinancetogo, reel Debex7eiZZu)

His simulated run (true Sharpe 1, daily vol 1%, five years, seed 22: t = 1.50,
p = 13.3%, realised Sharpe 0.67 — not significant despite a real edge) is
**his, on his simulation**; this notebook reproduces the method on seeded
synthetic data (seed 22 lands on essentially the same numbers) and extends it
to power and multiple-testing corrections.

| Notebook | Method | Curriculum link |
|---|---|---|
| `hypothesis_testing.ipynb` | Null/t/p/CI equivalence, power over 10,000 histories (true Sharpe 1, 5y: ~61% detection), t ≈ Sharpe × √years table, 100 dead strategies (~5 false positives; Bonferroni/Benjamini–Hochberg), caveats + claimed-edge checklist | Statistics & validation phases; mirror image of the teardown — real edges that cannot prove themselves |

## Stat-arb toolkit (after QuantFinance.ai @quantfinance.ai, post Dg3akveozvf)

His four tools — PCA residual portfolios, Johansen cointegration, OU s-score,
turnover-penalized sizing — labelled by him as simulated/single-path/noisy.
This notebook builds all four on a seeded synthetic factor model with known
structure (30 stocks, market + sector factors, OU residuals), so results are
method checks that flatter every step, not market claims.

| Notebook | Method | Curriculum link |
|---|---|---|
| `stat_arb_toolkit.ipynb` | PCA residuals (top-4 factors 82.8% of variance; half-life recovered median 24d vs true 19d), hand-implemented Johansen trace test (rank 1 found, hedge ratios recovered, RW control clean), rolling OU s-score strategy (enter \|s\|>1.25, exit \|s\|<0.5), turnover-penalized sizing (turnover −46%; net Sharpe @10bp 2.76 vs naive 1.75, naive underwater @20bp) | Stat-arb phase; Isichenko *Quantitative Portfolio Management* end to end; cost decay + significance from the two skepticism notebooks |

## Three financial models (after @nishantaqc, reel DgcOGV6S9LC)

His three models — IPO, Sum-of-the-Parts, option pricing — built here on
invented round numbers, labelled synthetic throughout. Frameworks, not
valuations of anything real.

| Notebook | Method | Curriculum link |
|---|---|---|
| `three_financial_models.ipynb` | IPO cap table/proceeds/dilution across a $14–$18 range (mid: $240m gross, $222.6m net, founders 47.1%→40.0%); SOTP conglomerate (EV $15.4bn, equity $12.2bn vs $9.8bn market cap = 19.7% discount that mostly evaporates at 0.85× multiples); Black–Scholes + Greeks, CRR binomial convergence (error −0.025 @100 steps, −0.0025 @1000), American put premium 0.79, implied-vol inversion, Monte Carlo cross-check | IB/PE/VC modeling lane + derivatives-pricing core; pairs Monte Carlo notebook and Computational-Finance-Course repo |

## Three finance portfolio projects (after @nishantaqc, reel DgzFqc0BdGe)

His three builds — equity research terminal, statement analysis engine,
FP&A engine — built Dec 21, 2026 on seeded synthetic data, labelled
throughout. Frameworks, not valuations of anything real.

| Notebook | Method | Curriculum link |
|---|---|---|
| `equity_research_terminal.ipynb` | 5y FCF forecast, CAPM/WACC build-up (9.11%), DCF both terminal values (Gordon $34.86 vs exit-multiple $43.43; TV ~80% of EV), WACC×g sensitivity grid, peer comps (EV/Rev, EV/EBITDA, P/E medians $38.83/$33.52/$37.02), football field vs $38 synthetic price | IB/equity-research lane; pairs three-models notebook, OpenBB as live-data swap |
| `financial_statement_analysis.ipynb` | 5y synthetic statements with planted channel-stuffing year; ratio dashboard, DuPont, common-size/trend, accruals flag (receivables +113% vs revenue +25%, CFO/NI 1.15→0.39), Beneish M-score (clean ≈ −2.50, planted −0.91 vs −1.78 threshold) | Forensic accounting; cross-statement checks over single-ratio health |
| `fpa_forecasting_engine.ipynb` | Driver-based monthly P&L (units×price, recovered seasonality), base/bull/bear 2026 (revenue $193.0m/$205.8m/$178.7m), sensitivity tornado (COGS ratio dominates), exact price/volume/mix variance bridge (+$0.10m/+$0.08m/+$1.22m = +$1.40m, no plug), rolling forecast re-base ($193.0m→$188.4m) | Corporate finance/FP&A lane; budget as accountability baseline vs forecast as steering number |

## Wave equation simulator (after Mario @mario.ships, reel DfPvsXetLBa)

His first of "3 Python projects that make recruiters stop scrolling" — the
other two (portfolio dashboard, NN from scratch) are already covered by the
optimiser/python-for-finance notebooks and the AI-math on-ramp. Built
Dec 21, 2026 on a synthetic unit-square membrane, labelled throughout.

| Notebook | Method | Curriculum link |
|---|---|---|
| `wave_equation_simulator.ipynb` | 2D damped wave equation, explicit 5-point finite differences (81×81 grid); CFL demonstrated (r=0.60 bounded vs r=0.85 blow-up past 1e6 in 36 steps, limit 1/√2); energy conserved at γ=0 (ratio 0.992 @t=3), decays ≈e^(−2γt) with damping; snapshots + 3D surfaces; bridge to Black–Scholes PDE pricing with a miniature explicit FD pricer (200 nodes, 1,778 steps, price 10.4550 vs BS 10.4506) | Numerical-methods phase; pairs Financial-Models repo (BS PDE) and three-models notebook — the fourth pricing road (formula/tree/MC/PDE) |

## PCA diversification collapse (after Gapodox @trygapodox, reel Dg-8tdzMHAY)

Rolling 21-day PCA on standardized returns; their real-data finding (8 mega-cap
tech, Apr 2025: PC1 91.6%, effective dimensions 4.98→1.19, avg correlation
0.17→0.90) rebuilt on a seeded synthetic factor model with a planted
calm→stress→calm correlation regime shift, labelled throughout.

| Notebook | Method | Curriculum link |
|---|---|---|
| `pca_diversification_collapse.ipynb` | 8 synthetic assets, 504 days, planted stress quarter; rolling 21d standardized PCA: calm PC1 26.4% / D 5.79 / avg corr 0.03 → stress peak PC1 88.8% / D 1.26 / avg corr 0.87 → recovered 28.8% / 5.49; drop-biggest-day robustness 88.8%→85.8%; equal-weight portfolio vol 7.6% calm vs 40.8% stress (single-name 18.5% vs 44.3%) | Risk strand; participation ratio as regime gauge, pairs risk-throttle/liquidity-map |

## Breeden–Litzenberger implied PDF (after QuantPad @quantpad, reel DhBt8zls50B)

Risk-neutral density from call prices, f(K) = e^(rT)·∂²C/∂K², built Dec 21,
2026 on a seeded synthetic smile (20% ATM, downside skew), labelled throughout.

| Notebook | Method | Curriculum link |
|---|---|---|
| `breeden_litzenberger_implied_pdf.ipynb` | Synthetic smile → call chain → density via second strike derivative (integrates 1.0009, mean 100.71 vs forward 100.50); implied skew −0.55 vs lognormal +0.30; P(S_T<80) 2.96% implied vs 0.93% lognormal (3.2× crash tail); one quote bumped +$0.35 → butterfly cost −0.66, density −0.134 at K=100 (negative density = arbitrage) | Derivatives-pricing core; market-implied road beside formula/tree/MC/PDE; QuantPad noted as AI-IDE tooling |

## LSTM vs naive baseline (after @chatgpt_llm, reel Dg4REiGqt8T)

Price-level R² illusion vs the naive copy-yesterday forecast (Hyndman &
Athanasopoulos); Fischer & Krauss (2018) returns/direction evaluation.
Built Dec 21, 2026 on a seeded synthetic random walk with weak planted
AR(1) signal (φ=0.10), labelled throughout; ridge on lags, not an LSTM —
the illusion is model-agnostic.

| Notebook | Method | Curriculum link |
|---|---|---|
| `lstm_vs_naive_baseline.ipynb` | Levels ridge R² 0.9900 vs naive 0.9904 (naive wins RMSE too); returns-space R² −0.036, hit 47.7%, corr −0.06 — worse than predicting zero; honest returns-space ridge recovers lag-1 weight ≈φ, R² +0.0033, hit 52.4% (z +1.87) | Validation strand; baseline discipline, pairs backtest-overfitting notebook |


## Overnight vs intraday decomposition (after @quantpapers, reel DeF6WMaB-NX)

"Strikingly Suspicious Overnight and Intraday Returns" — Micron since 1990
nights-only +138,330,342%, days-only −99.92%. Rebuilt Dec 21, 2026 on seeded
synthetic sessions (planted overnight +8 bp/day, intraday −5 bp/day, 5,040
days), labelled throughout; headline % deflated to bp/day, Sharpe, net-of-cost.

| Notebook | Method | Curriculum link |
|---|---|---|
| `overnight_intraday_decomposition.ipynb` | Exact log decomposition close-to-close = overnight + intraday; overnight 227% of total log return on 30% of variance, Sharpe 1.40 vs intraday −0.52; nights-only 34.4× vs days-only 0.14× vs hold 4.7×; cost sweep: breakeven 3.5 bp one-way, 2 bp halves Sharpe to 0.60, 5 bp loses for 20 years | Anomalies/microstructure; execution timing as cost variable, pairs liquidity-map/impact-curve |

## Kalman filter trend (after @quantmechanicslab, reel DhNJppathVR)

Local-level-plus-trend Kalman filter vs 50-day moving average; their real-data
test (matched flip rate 13.2 vs 13.7/yr, turn lag 7.4 vs 16.8 days at 8
bear-market turns since 2000) rebuilt Dec 21, 2026 on seeded synthetic trend
regimes with known turn dates, labelled throughout; clean planted breaks
flatter the filter, caveated in-notebook.

| Notebook | Method | Curriculum link |
|---|---|---|
| `kalman_filter_trend.ipynb` | Predict/measure/blend from scratch; q_slope grid-matched so flips 26 (2.6/yr) <= MA50 36 (3.6/yr), then turn lag at 8 planted turns: Kalman mean 4.8d vs MA50 25.8d, earlier 8/8; steady gain level 0.285 / slope 0.047; impulse response front-loaded vs MA flat 1/50; dynamic hedge ratio: Kalman beta RMSE 0.105 vs OLS-60d 0.303 (shift window 0.042 vs 0.235) | State-space strand; dynamic beta pairs stat-arb toolkit, cantaro86 Kalman series |


## Run

```bash
pip install numpy pandas matplotlib scipy jupyter
jupyter notebook
```

Reading list companions: Feller *Probability Theory*, Isichenko *Quantitative
Portfolio Management*, Hand *Dark Data*, Downey *Think Bayes*, Huff *How to
Lie with Statistics*.
