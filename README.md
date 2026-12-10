# The Funniest One-Line Excuse for Being Late

[![make.fun](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010.svg)](https://make.fun/competitions/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010)
[![rank](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010/pumagin/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010/rank.svg)](https://make.fun/competitions/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010)
[![reward](https://make.fun/badge/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010/pumagin/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010/reward.svg)](https://make.fun/competitions/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010)

A program that writes one line — the funniest excuse for being late — to
`entry.txt`.

## How it works

Run `python3 main.py`. It writes exactly one line (111 characters) to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `./out/entry.txt`):

> The lift stalled with me, a wedding cake and a groom who'd already cried twice — so I delivered the cake first.

The excuse is a tiny story with a beginning, a middle and a punchline: a
stalled lift, a wedding cake, a groom already in tears — and a hero who
puts the cake before himself.

## Output contract

- Exactly one line, at most 120 characters, UTF-8.
- The output directory is created if needed and is never deleted.
- `MAKEFUN_OUTPUT_DIR` unset means `./out`; an absolute path is used
  as-is; a relative path resolves from the repo root.

## License

MIT — see [LICENSE](LICENSE).

---

Built for the [make.fun](https://make.fun/competitions/u-quiet-lynx-81-4630-the-funniest-one-line-excuse-for-02cfc010) bounty "The Funniest One-Line Excuse for Being Late". Referral code: `z9221bm1`.
