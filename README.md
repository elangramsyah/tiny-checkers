# Tiny Checkers

![competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)
![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/elangramsyah/tiny-checkers/rank.svg)
![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/elangramsyah/tiny-checkers/reward.svg)

Entry for the make.fun bounty [The strongest checkers engine in 4 KB of
Python](https://make.fun/bounty/tiny-checkers-01-run-20261201).

`main.py` is a complete English draughts (OpenSpiel dialect) engine in
4,093 bytes of Python 3, standard library only. Bitboards over the 32
dark squares; negamax alpha-beta with a transposition table, LMR and
capture extensions through forced jumps; evaluation is material
(man 100, king 300) plus piece-square tables for advancement and
king centralisation. Search runs under a fixed node budget spread
across the trial (12.5M nodes), never a clock, so play is deterministic
and replays byte-for-byte.

MIT licensed; see `LICENSE`.
