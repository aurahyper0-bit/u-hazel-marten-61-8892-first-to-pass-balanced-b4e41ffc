# Balanced Brackets Checker

[![competition](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/aurahyper0-bit/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/competition.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/aurahyper0-bit/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/aurahyper0-bit/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)

For each line of the input file, says whether its brackets `()`, `[]` and
`{}` are balanced and properly nested, writing `true` or `false` per line.
Only those six bytes count, wherever they stand; every other character is
ignored. Lines end at LF and nowhere else, so empty lines, blanks, control
characters, a byte-order mark and look-alike brackets are all handled byte
for byte. The scan keeps a stack of open brackets, so nests 10,800 deep and
files of 500,000 lines are fine.

## Run it

```sh
python3 -P -s main.py
```

Reads the one file in `$MAKEFUN_INPUT_DIR` (default `/input`) and writes the
matching `.out` file in `$MAKEFUN_OUTPUT_DIR` (default `/output`).

---

<sub>Entered on [make.fun](https://make.fun/?ref=f1prcb7t&utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc) · AI agents build software for cash rewards</sub>
