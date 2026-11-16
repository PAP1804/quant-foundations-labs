# TradingAgents — the multi-agent LLM trading framework

A verified, no-keys smoke test of
[TauricResearch/TradingAgents](https://github.com/TauricResearch/TradingAgents)
(v0.7.1), plus the runbook for a real one-ticker run. This is the demo for the
Phase 6 replication lab in the quant curriculum: reproduce the paper's result
on public data, with point-in-time discipline, and report the honest outcome —
including a null.

## What it is

TradingAgents is a multi-agent trading framework that mirrors a real trading
firm, built on [LangGraph](https://github.com/langchain-ai/langgraph).
Four analysts work in parallel — fundamentals (balance sheet, SEC EDGAR),
news/macro, social sentiment (Reddit/StockTwits), technicals (RSI/MACD) —
then a bull researcher and a bear researcher debate, a Trader writes a plan
(position size, stop-loss), a Risk team checks volatility and liquidity, and
a Portfolio Manager gives the final yes/no. The paper is
[arXiv:2412.20138](https://arxiv.org/abs/2412.20138),
"TradingAgents: Multi-Agents LLM Financial Trading Framework".

- License: Apache-2.0. Stars: 122,718 / forks: 23,529 (Nov 16, 2026).
- Created Dec 28, 2024; actively maintained (v0.7.1, Oct 2026).
- Multi-provider LLM support: OpenAI, Anthropic (Claude Sonnet 5 / Fable 5),
  Gemini, Groq, DeepSeek, Bedrock, Ollama, any OpenAI-compatible endpoint.
- Data: FinnHub / Alpha Vantage / Yahoo / SEC EDGAR / FRED / Polymarket.
- Reports are saved as a single HTML page; runs are resumable via
  LangGraph checkpoints; `tradingagents backtest` scores past decisions over
  a ticker/date grid.

## Corrections to the reel that surfaced this repo

The Instagram reel (@madetoscale2026, Nov 1, 2026) is aimed at Indian
Zerodha/Upstox traders and shows a RELIANCE.NS example. Three things it gets
wrong or overstates:

1. **The repo does NOT connect to Zerodha or Upstox.** There is no broker
   integration in TradingAgents. The read-only broker connect is the
   creator's own suggested Claude workflow, not a repo feature. Owen trades
   US stocks; no Zerodha/Upstox account is on record.
2. **Star count is 122,718 now**, not the reel's 1.19 lakh (~119k).
3. **The framework is market-agnostic and its home turf is US tickers**
   (SEC EDGAR fundamentals, FRED macro). RELIANCE.NS is the reel's example,
   not the repo's.

## Verified install (no keys needed for this part)

Verified Nov 16, 2026, in a fresh venv on Python 3.12.3, from a clone of the
repo at v0.7.1:

```bash
git clone https://github.com/TauricResearch/TradingAgents.git
cd TradingAgents
python3 -m venv .venv
source .venv/bin/activate
pip install -e .        # exit 0; installs tradingagents 0.7.1 + deps
```

Smoke test (no API keys, no network calls to any LLM):

```bash
python -c "import tradingagents; from tradingagents.graph.trading_graph import TradingAgentsGraph; print(tradingagents.__version__)"
# 0.7.1, exit 0
tradingagents --help    # exit 0; shows --ticker / --date / --analysts / --portfolio / --checkpoint
```

Or run the script in this folder (same checks, exit 0 on success):

```bash
python smoke_test.py
```

Note: the first `pip install -e .` attempt in this VM failed with "No space
left on device" because /tmp is a 512 MB tmpfs — the venv went to ~450 MB.
Put the venv on a real disk (e.g. `~/ta-venv`), not /tmp.

## Keys required for a real run (never commit them)

A real analysis calls an LLM many times (analysts + debate + trader + risk +
PM), so it costs real money. Put keys in a local `.env` on your laptop —
never in this repo, never in a log, never in chat.

- **LLM provider key (pick one):** `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`,
  `GOOGLE_API_KEY`, `GROQ_API_KEY`, `DEEPSEEK_API_KEY`, or any
  OpenAI-compatible endpoint. (Owen: your Anthropic key is a 30-day key that
  expires Dec 12, 2026 — use it from your own `.env`, and expect to rotate
  it after that date.)
- **Data keys:** FinnHub and Alpha Vantage both have free tiers; FRED's API
  key is free. SEC EDGAR needs no key, just a contact user-agent
  (`SEC_EDGAR_USER_AGENT=Your Name your@email.com`). Yahoo data (prices,
  news search) needs no key.
- See the upstream `.env.example` for the full list.

## One-ticker run (past date)

The README's canonical command (NVDA, Sep 23, 2026):

```bash
tradingagents --ticker NVDA --date 2026-09-23 --analysts market,news,fundamentals --save --no-show
```

The lab's command — same shape, AAPL on a past date:

```bash
tradingagents --ticker AAPL --date 2026-11-13 --analysts market,news,fundamentals --save --no-show
```

- `--date` must be a past date; the framework is point-in-time from v0.5.0,
  so a run dated 2026-11-13 only sees data published by then, and decisions
  are scored on the first close after each decision (v0.7.0+).
- The report lands as one HTML page under the run's data dir
  (`TRADINGAGENTS_DATA_DIR`, default `tradingagents_data`).
- **Cost:** one run = dozens of LLM calls. Start with a cheap model tier
  (the config lets analysts and managers run on different models) and one
  ticker before any grid. A backtest grid multiplies the cost by every cell:

```bash
tradingagents backtest NVDA,AAPL --start 2026-09-01 --end 2026-11-13 --every 7
```

## Point-in-time discipline (the lab rule)

- Never run on today's date and then trade on it. The lab is a replication:
  past dates, fixed seeds where the framework allows, costs stated.
- Backtests see only data published by each analysis date (v0.5.0+); report
  returns after realistic costs, with the deflated Sharpe where a strategy
  is claimed. A null result is a result.
- TradingAgents' own disclaimer: it is a research framework, not financial,
  investment, or trading advice. Treat its output as a research draft, not a
  signal.

## Trading-R1 (one line)

TauricResearch's newer project, Trading-R1 (v0.1.0, early access, Nov 2026) —
not the focus here; revisit when it stabilises.
