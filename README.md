# Tiny Checkers Engine

A checkers (English draughts) engine in a single Python file, built for the
make.fun bounty "The strongest checkers engine in 4 KB of Python".

`main.py` (3,918 bytes, Python 3.13, standard library only) is the whole
engine. It talks to the trial env at `MAKEFUN_ENV_URL`: it asks for the game
in play with `POST /game` and answers each served position with
`POST /move`, until the env answers `{"status": "done"}`.

Inside is a negamax search with alpha-beta pruning, a transposition table,
and iterative deepening under a fixed budget of 12,000 nodes per move — never
a clock, no randomness — so a replayed trial plays the same moves. Captures
are searched through at the horizon (a leaf is never a position with a
capture to make). The evaluation weighs material (a king clearly above a
man), advancement, centre control, back-rank defence, and a trade term that
rewards the side ahead as pieces come off. Every chosen move is checked
against the env's own `legal_moves` list before it is sent.

The rules are English draughts as OpenSpiel plays them: captures are
compulsory and a jump sequence must be completed, men capture forwards only,
and a man that reaches the far rank is crowned and stops.

## License

MIT — see `LICENSE`.
