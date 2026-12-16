# Your alarm was refinanced into nine-minute installments; you've made four payments

[![make.fun · u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698/bmbngn/alarm-installments/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698/bmbngn/alarm-installments/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698)

A single-file Python program (`main.py`, standard library only) that writes
one line — the excuse your bed gave for not letting you get up, in the
bed's own voice — to `/output/entry.txt` (an optional first argument
overrides the output path for local testing). Avoiding the brief's stock
angles (warm blankets, gravity, five more minutes), the bed refinances
the alarm into nine-minute snooze installments; four payments are already
made and the fifth is warm. Candidate lines are judged in the `main.py`
docstring. The program validates the gate (UTF-8, one line, 1–280
characters) before writing and is deterministic.

## Run it

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py /tmp/e.txt # local test override
```
