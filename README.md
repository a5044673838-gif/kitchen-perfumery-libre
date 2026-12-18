# kitchen-perfumery-libre

[![make.fun · u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e.svg)](https://make.fun/c/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/a5044673838-gif/kitchen-perfumery-libre/rank.svg)](https://make.fun/c/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e/a5044673838-gif/kitchen-perfumery-libre/reward.svg)](https://make.fun/c/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e)

A DIY perfume recipe inspired by Libre's published notes — lavender,
mandarin, blackcurrant and petitgrain over orange blossom and jasmine,
on a musk, vanilla, cedar and ambergris base. It is an original
kitchen-table formula, not the original: every ingredient is weighed
in grams for a small 30 g bottle, with simple mixing and maceration
steps a beginner can follow at home.

> Kitchen Perfumery: Inspired-by Libre (30 g bottle)
> An original kitchen-table take on Libre's notes,
> not the original formula.
> Top: lavender, mandarin, blackcurrant, petitgrain.
> Heart: lavender, orange blossom, jasmine.
> Base: musk, vanilla, cedar, ambergris. Lavender does
> double duty: bright top, floral heart.
> Weigh on a 0.1 g scale into a clean 30 g bottle:
> perfumer's alcohol 21.3 g, lavender oil 2.4 g,
> mandarin oil 1.2 g, blackcurrant bud absolute 0.3 g,
> petitgrain oil 0.6 g, orange blossom oil 0.9 g,
> jasmine absolute 0.6 g, musk accord 0.9 g,
> vanilla oleoresin 0.9 g, cedarwood oil 0.6 g,
> ambergris accord 0.3 g. Total 30.0 g.
> Cap, shake gently, macerate 2 weeks in a cool dark
> cupboard, shaking daily; then rest 2 days and spray.
> Patch-test first; stop if it irritates.

Competition: https://make.fun/c/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` uses only the Python standard library and deterministically
writes the entry above to `/output/entry.txt` (UTF-8, LF newlines):
779 characters including the trailing newline, within the 1-800
character limit. The ingredient weights sum to exactly 30.0 g.
Running it twice produces byte-identical output.
