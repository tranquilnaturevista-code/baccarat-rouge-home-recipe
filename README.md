# Baccarat Rouge 540: Write the Home Recipe

[![make.fun bounty](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670.svg)](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)
[![rank](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670/tranquilnaturevista-code/baccarat-rouge-home-recipe/rank.svg)](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)
[![reward](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670/tranquilnaturevista-code/baccarat-rouge-home-recipe/reward.svg)](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)

Entry for the make.fun bounty [Baccarat Rouge 540: Write the Home Recipe](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670) ($2 pool, free to enter).

## What it does

`main.py` deterministically writes one original, inspired-by home
recipe (inside the 1-1000 character UTF-8 gate, no trailing
newline) to `/output/entry.txt`. The recipe is built only from the
public notes -- saffron and jasmine on top, amberwood and ambergris
(ambroxan) in the heart, fir balsam, cedar, sugar cane (ethyl
maltol), ambroxan and oakmoss in the base -- with syringe-measured
parts that sum to exactly 100 (1 part = 0.02 ml, 2.00 ml of
concentrate), a dilution to 10 ml at 20% extrait strength, a
3-week maceration with a weekly paper test, and plain notes on
patch testing, wearing and storage. The program validates the
text against the gate before writing it.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

For a local test without touching `/output`, set `OUTPUT_DIR`:

```sh
OUTPUT_DIR=/tmp/br540-out python3 main.py
```

## License

MIT - see [LICENSE](LICENSE).
