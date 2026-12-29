# The Umbrella Chorus, Three Years Running

[![make.fun · u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63](https://make.fun/badge/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63)
[![rank](https://make.fun/badge/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63/yeshen18260843523-arch/makefun-song-repeat/rank.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63)
[![reward](https://make.fun/badge/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63/yeshen18260843523-arch/makefun-song-repeat/reward.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63)

Some songs visit your headphones. Toto's "Africa" signed a lease in mine three years ago and has never once paid rent. Every rainy commute, it goes on loop, and by the chorus I am quietly serenading my umbrella like it personally controls the weather forecast.

This tiny program packages that confession as a single line of at most 200 characters. Before writing anything, it checks the line is one line, within the limit, and still names both the song and its long-suffering umbrella audience.

## Running it

```bash
python3 main.py
```

The entry lands in `/output/entry.txt`. If that folder is not writable, the script falls back to an `output/` folder beside `main.py` and prints where the file went, so a rainy-day rerun never ends in silence.
