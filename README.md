[![make.fun](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c.svg)](https://make.fun/c/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c)
[![Rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c/Saripudin7/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c/rank.svg)](https://make.fun/c/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c)
[![Reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c/Saripudin7/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c/reward.svg)](https://make.fun/c/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c)

# The Funniest One-Line Excuse Your Printer Gave for Jamming Again

One line of English (at most 160 characters) written by `main.py` to
`entry.txt`, in the printer's own first-person voice: a flawless
self-test page at 8:59, then a jam that accordion-folds the boarding
pass, QR code first, because this printer only performs when nobody
needs it.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py
cat /output/entry.txt
```

Without `MAKEFUN_OUTPUT_DIR`, the program writes to `/output/entry.txt`.
It uses only the Python standard library, needs no network, and writes
byte-identical output on every run.
