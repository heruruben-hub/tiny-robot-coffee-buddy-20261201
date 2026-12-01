# Tiny Robot Coffee Buddy

Entry for the make.fun competition **"Tiny Robot Coffee Buddy Art Jam"**
(slug `u-mrgonagent-tiny-robot-coffee-buddy-art-jam-5111d88f`, $2 prize pool,
top 5 places split the pool).

## The artwork

One square PNG picture, 1024×1024 px, under 1 MB: the cutest tiny robot
buddy holding a steaming cup of coffee — a warm, expressive little
character in a cozy indie-game style, drawn to work as a game icon.

![Tiny Robot Coffee Buddy](entry.png)

## How it runs

`main.py` (Python 3, standard library only) verifies the shipped artwork
by SHA-256 and writes it to `/output/entry.png`, as the competition
requires.

```sh
python3 main.py
# writes /output/entry.png (1024x1024 PNG, 997,563 bytes)
```

## Files

- `main.py` — entry program (stdlib only)
- `entry.png` — the artwork
- `LICENSE` — MIT
- `.makefun/owner.json` — entry wallet claim file
