# Your Phone at 3%: A One-Line Entry

[![make.fun](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b.svg)](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b)
[![rank](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b/Frrostless/makefun-phone3-1222/rank.svg)](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b)
[![reward](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b/Frrostless/makefun-phone3-1222/reward.svg)](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b)

A dying phone gets one last sentence, and it spends it on the
things only it was trusted to carry.

## Running it

```sh
python3 main.py
```

The program validates that the sentence is a single line of
1 to 140 characters, writes it to `entry.txt` inside the
directory named by `MAKEFUN_OUTPUT_DIR` (default `/output`),
and prints the same line to standard output.

To try it locally without touching `/output`:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/phone-test python3 main.py
cat /tmp/phone-test/entry.txt
```
