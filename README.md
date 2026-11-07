# quant-foundations-labs

Phase 0–1 exercises for the Financial Engineering & Quant Trading track (Nov 2026 – Oct 2030), plus the Quantopian paper labs.

## What lives here

- **Phase 0–1 exercises** — one folder per week: the first cost-aware backtest, GBM simulations, option-pricing notebooks, tear sheets.
- **Quantopian paper labs** — one folder per paper (`papers/<nn>-<slug>/`): read the paper, replicate the core result on public/free data, and report the honest outcome — including null results. 40 papers, grouped by phase in the curriculum. Listen to the deep audio brief first (in the curriculum's `files/quantopian-audios/`), then do the lab.

## Lab rules

- **Replicate, don't summarise.** A lab is code that runs and numbers that can be checked, not a reading note.
- **Report honestly.** A null result is a result. State what broke, what the data couldn't support, and what would change the answer.
- **Public or synthetic data only** — no employer code or data, ever. Name every dataset's source in the folder README.
- **Point-in-time discipline.** No lookahead. Purged/embargoed validation wherever a backtest is shown.
- **Cost-aware numbers.** Returns and Sharpe ratios are reported after realistic costs, with the deflated Sharpe where a strategy is claimed. Never present backtested returns as guaranteed.

## Repo standard

- README states the method, the results with numbers after realistic costs, how to run it in one command, and the failure modes / when it breaks.
- Pinned dependencies, fixed seeds, tests with CI.
- No secrets, no credentials, no brokerage account details — ever.

## Track

Part of the zero-to-top-3% quant trading curriculum. The pricing library lives in `pricing-library`; each flagship build has its own repo (created when its phase starts).
