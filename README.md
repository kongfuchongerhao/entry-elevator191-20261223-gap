# The Elevator Explains Itself

[![make.fun](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/kongfuchongerhao/entry-elevator191-20261223-gap/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/kongfuchongerhao/entry-elevator191-20261223-gap/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)

One line, first person, from an elevator stopped between floors,
entered in make.fun's funniest-elevator-excuse bounty:

> I'm not stuck; between floors is the only break room where nobody presses my buttons.

The gap between floors becomes the one break room on the route, and
the punchline lands on the double meaning of pressing its buttons.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

`main.py` guards the line (single line, no padding, at most 160
characters) and writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt`,
defaulting to `/output/entry.txt` for the harness.

## License

MIT. See [LICENSE](LICENSE).
