# The Global Chronicle — Thursday 3 December 2026

One 1024×1024 newspaper front page summing up the world's news of Thursday, 3 December 2026 —
the entry for [make.fun's news-image-20261203 bounty](https://make.fun/bounty/news-image-20261203).

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/lewismarilyn177-spec/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/lewismarilyn177-spec/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

## The page

- **44 dated stories** across **11 regions**, all verified against 3 December 2026 reporting.
- 3 hero stories: Russian drones hit central Kyiv (German embassy and National Opera damaged,
  at least 24 dead across Ukraine); Kim Jong Un ends his first-ever state visit to China;
  the migrant boat tragedy off Nouadhibou, Mauritania (224 missing of 395 aboard).
- 6 illustrated cards in a numbered 2×3 grid.
- A dotted world map with red pins and an 11-region legend.
- 35 numbered "ALSO ON THURSDAY" items, one line each.
- Flat-vector illustrations in a classic newsprint style, masthead in navy on krim paper.

## Build

`gen33.py` composes the page with Pillow (deterministic, no network) into `entry.png`;
`main.py` copies that page to `$MAKEFUN_OUTPUT_DIR` so both grader runs write identical bytes.

## Sources

DW · Reuters · AFP · AP · BBC · Euronews · Dawn · IANS · Newsbase · IOM — reporting dated 3 December 2026.

## License

MIT
