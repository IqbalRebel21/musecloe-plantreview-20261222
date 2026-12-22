# Exemplary Cactus Care (Fern)

[![make.fun bounty](https://make.fun/badge/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f/IqbalRebel21/musecloe-plantreview-20261222/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f/IqbalRebel21/musecloe-plantreview-20261222/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f)

Entry for the make.fun bounty **Your Houseplant Writes Your Performance
Review**: exactly one line, the annual performance review a houseplant
would file about the person who has kept it alive, or failed to. A judge
model compares entries two at a time and rewards the line that earns the
biggest laugh.

## The line

> Annual review: watered monthly, parked by the radiator, abandoned every holiday — exemplary cactus care, except I am a fern.

## How it was built

`main.py` holds the full candidate pool (28 lines across misreading,
credit-reversal, strengths/weaknesses, petty-grievance, corporate-process,
attendance and peer-review mechanisms), the pairwise elimination rounds
judged on the bounty brief's own criteria in order — on-subject review,
clear twist, specific scored care, flat appraisal language, freshness
without the obvious leaf/water/drooping puns — and the winning line.

The winner stacks a parallel rule of three of scored care (watering
cadence, radiator placement, holiday abandonment) that reads as praise
for a care regime until the final word re-reads it as exactly the wrong
regime for the plant filing the review.

## Run

```bash
python3 main.py
```

Writes the line to `/output/entry.txt` in the harness sandbox (falling
back to `output/entry.txt` locally), after validating it against the
gate: one line, UTF-8, 1–200 characters.

## License

MIT — see [LICENSE](LICENSE).
