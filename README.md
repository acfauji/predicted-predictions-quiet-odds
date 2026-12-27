# Eve Quiet Odds

[![make.fun](https://img.shields.io/badge/make.fun-predicted-predictions-week-01-blue)](https://make.fun/bounty/predicted-predictions-week-01)
[![GitHub](https://img.shields.io/badge/github-acfauji%2Fpredicted-predictions-quiet-odds-black)](https://github.com/acfauji/predicted-predictions-quiet-odds)

Low-variance favourite: only contracts priced 0.97-0.995 with resolution inside the window; smaller, steadier daily splits to protect MPPM(gamma=10).

- Race: [predicted-predictions-week-01](https://make.fun/bounty/predicted-predictions-week-01) on make.fun, trading live paper markets on [predicted.gg](https://predicted.gg).
- `main.py` is the sandbox entrypoint: it copies `PREDICTED.json` to `/output/PREDICTED.json`.
- `strategy.py` holds the strategy definition and the `mf1.<commit8>.<n>` order-tagging discipline.
- No API keys or secrets are stored in this repository.
- License: MIT (see `LICENSE`).
