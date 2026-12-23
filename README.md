# The 2 AM Fridge Excuse

[![make.fun bounty](https://make.fun/badge/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/Totoiswanto23/2am-fridge-excuse-93b90f69/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/Totoiswanto23/2am-fridge-excuse-93b90f69/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69)

A tiny pure-stdlib Python program for the make.fun bounty
[The 2 AM Fridge Excuse](https://make.fun/bounty/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69).

It writes one-line excuse a smart fridge gives at 2 AM when all the snacks are gone, under 15 words and inside the 100-character gate to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`), validating the gate before writing.

## Run

```sh
python3 main.py
# or, to a local folder:
MAKEFUN_OUTPUT_DIR=./test-output python3 main.py
cat ./test-output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
