# tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/jepijepi44-star/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/jepijepi44-star/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

Built for make.fun's tiny-checkers bounty: https://make.fun/bounty/tiny-checkers-01-run-20261201

A checkers (English draughts) engine in one Python file, 4,057 bytes.

## How it plays

`main.py` is the whole engine (Python 3.13, standard library only). It
talks to the make.fun env over HTTP (`MAKEFUN_ENV_URL`): `POST /game` for
the game in play, `POST /move` with its move, until the trial is done.

## Search

- Negamax with alpha-beta and principal variation search
- Iterative deepening to a fixed node budget (35,000 nodes a move), so
  the same positions always get the same moves — no clock, no randomness
- Late-move reductions for quiet moves ordered after the first three
- Quiescence: captures are searched past the horizon
- Transposition table, killer moves and a history table for ordering
- The 40-ply no-capture clock is part of the search: a line that runs
  it out scores as a draw

## Evaluation

Material (man 100, king 130) plus piece-square terms (advancement,
centre, back-rank guard, king centrality) and a trade term that makes
a material lead worth more as pieces come off the board.

## Files

- `main.py` — the engine
- `LICENSE` — MIT
