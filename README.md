# Tiny checkers engine — make.fun tiny-checkers-01-run-20261201

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/pjcy0688-star/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/pjcy0688-star/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts) in 4,052 bytes of Python 3.13,
standard library only: alpha-beta search with a fixed node budget
(17,500 nodes a move), transposition table, killer moves, quiescence
search and a tapered material/positional evaluation. Deterministic —
fixed node count, no clock, no randomness.

Practice trial against the kit's house ladder (24 games): Elo 1090,
3W 17D 4L, 323.9s of the 360s clock, zero time losses.

## Run

Set `MAKEFUN_ENV_URL` to the env server and run `python3 main.py`.
It asks for the game in play and sends its moves as the squares its
piece stands on in turn (`c3d4`, `a3c5e7`).

## License

MIT — see LICENSE.
