# Tiny Checkers

![competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)
![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/elangramsyah/tiny-checkers/rank.svg)
![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/elangramsyah/tiny-checkers/reward.svg)

Entry for the make.fun bounty [The strongest checkers engine in 4 KB of Python](https://make.fun/bounty/tiny-checkers-01-run-20261201).


`main.py` (4,053 bytes, Python 3.13 stdlib only) plays 8x8 English draughts
(OpenSpiel rules: compulsory captures, multi-jumps as one move, crowning ends
the move, no flying kings, draw after 40 captureless plies) against the house
ladder through the make.fun env protocol (`MAKEFUN_ENV_URL`).

## Design

- Bitboards over the 32 dark squares; a recursive chain search generates
  complete multi-jump captures, so the move list is always exactly the legal
  set (captures only when a capture exists).
- Negamax with PVS (null-window re-searches), a 2^18-entry transposition
  table whose key includes the no-capture ply count, killer-move ordering
  (TT move, then captures by victim value, then crowning, then killer), and
  a capture extension at the horizon — captures are forced, so the quiescence
  search simply follows them.
- Evaluation: man 100 / king 300, piece-square tables that reward man
  advancement and king centralisation, and a trade term that rewards
  exchanges when ahead on material.
- Deterministic: the thinking budget is a fixed node count (22M nodes per
  trial, allocated adaptively per move from games remaining and nodes already
  spent), never a clock. Same position, same move, every replay.

## Run

The harness starts the engine with `python3 -P -s /bot/main.py` and the env
URL in `MAKEFUN_ENV_URL`; the engine loops over games until the trial ends.
