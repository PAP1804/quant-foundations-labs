# quant-foundations-labs

Phase 0–1 exercises for the Financial Engineering & Quant Trading track (Nov 2026 – Oct 2030), plus the Quantopian paper labs.

## What lives here

- **Phase 0–1 exercises** — one folder per week: the first cost-aware backtest, GBM simulations, option-pricing notebooks, tear sheets.
- **Quantopian paper labs** — one folder per paper (`papers/<nn>-<slug>/`): read the paper, replicate the core result on public/free data, and report the honest outcome — including null results. 40 papers, grouped by phase in the curriculum. Listen to the deep audio brief first (in the curriculum's `files/quantopian-audios/`), then do the lab.
- **TradingAgents demo** — `examples/tradingagents/`: a verified no-keys smoke test of TauricResearch/TradingAgents (v0.7.1, Apache-2.0), the multi-agent LLM trading framework, plus the runbook for a real one-ticker run. The Phase 6 replication lab.

## Lab rules

- **Replicate, don't summarise.** A lab is code that runs and numbers that can be checked, not a reading note.
- **Report honestly.** A null result is a result. State what broke, what the data couldn't support, and what would change the answer.
- **Public or synthetic data only** — no employer code or data, ever. Name every dataset's source in the folder README.
- **Point-in-time discipline.** No lookahead. Purged/embargoed validation wherever a backtest is shown.
- **Cost-aware numbers.** Returns and Sharpe ratios are reported after realistic costs, with the deflated Sharpe where a strategy is claimed. Never present backtested returns as guaranteed.

## TradingAgents

[TradingAgents](https://github.com/TauricResearch/TradingAgents) (TauricResearch, Apache-2.0, v0.7.1) is a multi-agent LLM trading framework on LangGraph: four analysts (fundamentals, news/macro, sentiment, technicals) → bull vs bear debate → Trader → Risk team → Portfolio Manager. Paper: [arXiv:2412.20138](https://arxiv.org/abs/2412.20138). See `examples/tradingagents/README.md` for the verified install, the keys a real run needs (local `.env` only, never committed), the one-ticker command, and the corrections to the reel that surfaced it — notably, the repo has **no Zerodha/Upstox integration** and its home turf is US tickers. The Phase 6 lab is to replicate the paper's result on public data with point-in-time discipline and report the honest outcome, including a null.

## Repo standard

- README states the method, the results with numbers after realistic costs, how to run it in one command, and the failure modes / when it breaks.
- Pinned dependencies, fixed seeds, tests with CI.
- No secrets, no credentials, no brokerage account details — ever.

## Track

Part of the zero-to-top-3% quant trading curriculum. The pricing library lives in `pricing-library`; each flagship build has its own repo (created when its phase starts).
