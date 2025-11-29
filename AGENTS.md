# Repository Guidelines

## Project Structure & Module Organization
- `main.py` fetches adjusted close prices from Tiingo for tracked tickers (currently META and BRK.B) and prints tail snapshots for analysis.
- Place helper modules under `src/` when logic grows (e.g., `src/data_fetch.py`, `src/plotting.py`) and import them from `main.py` to keep the entry point lean.
- Store sample datasets or cached exports under `data/` (ignored in VCS) and document any preprocessing scripts in that directory's README.
- Add tests under `tests/` mirroring the module structure, e.g., `tests/test_data_fetch.py` aligns with `src/data_fetch.py`.

## Build, Test, and Development Commands
- `python3 -m venv .venv && source .venv/bin/activate` — create and activate an isolated environment.
- `pip install tiingo pandas pytest` or `pip install -r requirements.txt` — install runtime and testing dependencies.
- `python main.py` — run the analyzer end-to-end; confirm API credentials are exported via `TIINGO_API_KEY` or stored in `config.json`.
- `pytest -q` — execute the test suite; add `-k ticker_symbol` to focus on a specific behavior.

## Coding Style & Naming Conventions
- Use Python 3.10+, PEP 8 style, and four-space indentation; prefer explicit imports over wildcard imports.
- Name dataframes using lowercase snake_case ticker hints (`meta_prices`, `brkb_series`) and keep functions verbs-first (`fetch_prices`).
- Format code with `black` (line length 88) and lint using `ruff` or `flake8` before submitting; CI should block unformatted code.

## Testing Guidelines
- Write `pytest` tests with descriptive function names (`test_fetch_prices_handles_rate_limits`).
- Mock the Tiingo client in unit tests via `pytest-mock` or `unittest.mock` to avoid network calls.
- Keep coverage above 90% for modules under `src/`; add regression tests whenever modifying API or calculations.

## Commit & Pull Request Guidelines
- No git history is present in this snapshot; adopt Conventional Commits (`feat: add sentiment overlay`) to keep history searchable.
- Each PR should describe the motivation, link related issues, and include CLI output or screenshots showing `python main.py` or `pytest` results.
- Tag any data schema or API key changes explicitly in the PR body and mention reviewers responsible for data compliance.

## Security & Configuration Tips
- Never commit real API keys; export them via environment variables or store them in `.env` and add that file to `.gitignore`.
- Rotate Tiingo credentials before sharing the repo and document any required scopes.
- When persisting fetched data, strip PII and redact proprietary columns before publishing datasets.
