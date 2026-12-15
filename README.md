# 🐱 ascii-cat

> A tiny, friendly project that prints cats made out of pure ASCII.

Created as a smoke test for the `gh` CLI workflow — no other purpose in life.

## What's in the box

| File | Purpose |
|------|---------|
| `cat.txt` | A curated collection of ASCII cat artwork, plus four taekwondo cats |
| `cat.py` | Tiny Python printer that displays a cat (default or random) |
| `LICENSE` | MIT — do whatever you want with these cats |

## Quick start

```bash
# Print the default cat
python3 cat.py

# Print a random cat from the collection
python3 cat.py --random

# See how many cats are in the file
python3 cat.py --list
```

## Sample output

```
  /\_____/\
 ( o   o )
  (  =  )
   (    )
```

One of the taekwondo cats you might get from `python3 cat.py --random`:

```
            /\_____/\                .--------------.
     _     /  >   <  \              (  HI-YAAAH!!!  )
    (@)   ( ==  w  == )              '--------------'
     \\    )   'O'   (
      \\.-'\_________/'-.
       \/   \  \ /  /    \
            |   V   |     `-.______________
       ~~=#=|##[X]##|          ____________(@)
       ~~=#=|  |     \_______________________________   \ | /
            |  |\____________________________________) -- * --
            |  |                                        / | \
            |  |
           _|  |_
          (______)
```

## Credits

Cat artwork was sourced from the wonderful collection at
[ascii.co.uk/art/cat](https://ascii.co.uk/art/cat). Each piece is
attributed in `cat.txt` where the original artist signed it.

The four taekwondo cats at the end of `cat.txt` (side kick, board
break, sparring, and ready stance) are original pieces drawn for
this repo.

## License

MIT — see [`LICENSE`](./LICENSE).
