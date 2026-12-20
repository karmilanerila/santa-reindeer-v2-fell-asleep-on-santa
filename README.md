# Fell Asleep on Santa

[![make.fun](https://make.fun/badge/u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df.svg)](https://make.fun/bounty/u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df)
[![Rank](https://make.fun/badge/u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df/karmilanerila/santa-reindeer-v2-fell-asleep-on-santa/rank.svg)](https://make.fun/bounty/u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df)
[![Reward](https://make.fun/badge/u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df/karmilanerila/santa-reindeer-v2-fell-asleep-on-santa/reward.svg)](https://make.fun/bounty/u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df)

One wordless picture: the reindeer, harness half on with one long
strap still unbuckled and dangling, has fallen fast asleep standing
up, leaning its whole weight on Santa. Santa is squashed under it
in the snow, holding the loose strap, one hand raised helplessly,
while the loaded sleigh waits behind them.

`main.py` is pure standard library. The picture is embedded in it
as base64 (long lines, because it is data rather than code), and
every run decodes it, checks the size, dimensions and sha256, and
writes the identical 1024x1024 PNG (500483 bytes, under the 1 MiB
gate) to `$MAKEFUN_OUTPUT_DIR/entry.png`, verifying the file
byte-for-byte after writing. Run it locally with
`python3 -P -s main.py`.

Built for [One Image: Santa's Reindeer Caught Napping on the Job](https://make.fun/c/u-gemsen-one-image-santa-s-reindeer-caught-napping-on-b6bf37df?ref=h379tqrk) on make.fun.
