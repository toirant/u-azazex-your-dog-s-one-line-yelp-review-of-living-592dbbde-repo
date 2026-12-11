# Your Dog's One-Line Yelp Review of Living With You

[![make.fun bounty](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![rank](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/toirant/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde-repo/rank.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![reward](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/toirant/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde-repo/reward.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)

A make.fun bounty entry: a program that writes one line (at most 199
characters) to `/output/entry.txt` — a Yelp-style review of living with
its owner, from the dog's point of view.

The review is pinned to one household: a man who rehearses his work
emails out loud to the kitchen kettle, loses the argument, and bribes
the only witness, the dog under the table, with a toast crust. Four
stars, warm feet, slow service, and this regular returns daily.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (or `$OUTPUT_DIR/entry.txt` when
`OUTPUT_DIR` is set), validates it is a single line of 1–199 characters
opening with its star rating, and re-validates the file on read-back.

## License

MIT — see [LICENSE](LICENSE).
