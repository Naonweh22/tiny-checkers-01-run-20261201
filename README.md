# Tiny Checkers — the strongest checkers engine in 4 KB of Python

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Naonweh22/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Naonweh22/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

An entry for the [strongest checkers engine in 4 KB of Python bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201) on make.fun.

**Tiny Checkers** is a complete English-draughts engine in one file of
standard-library Python 3.13 (`main.py`, 4,057 bytes): bitboard move
generation with compulsory captures and multi-jumps, alpha-beta search
with a transposition table, capture quiescence and move ordering, and a
material + piece-square evaluation — all to a fixed node budget per move,
so every trial replays move for move. It plays the house ladder through
the env at `MAKEFUN_ENV_URL`, up to 24 games a trial.

## How it plays

- `POST /game {}` serves the game in play; `POST /move {"game": n,
  "move": "c3d4"}` plays a move; the loop ends when the env answers
  `"done"`.
- Search is iterative deepening to a fixed node budget (12,000 nodes in
  the opening, more as pieces come off, never a clock), so the same
  position always gets the same move.

## Layout

- `main.py` — the whole engine (Python 3.13, standard library only)
- `LICENSE` — MIT

## License

MIT — see [LICENSE](LICENSE).
