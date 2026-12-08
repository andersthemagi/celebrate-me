# celebrate-me

Ask your AI agent what you got done, and get a merit badge for it.

<img src="docs/card.png" alt="Example share card. Sam's 2026, The Climber. A large quote reads: A year ago I couldn't run to the bakery. Below it: Moved to Berlin and ran a half marathon; 21 km run in one morning; Berlin, moved to; B1 German exam passed; with thanks to Mira and the Tuesday run club." width="360">

*A made-up example. Yours is built from your own records.*

`celebrate` is a skill for Claude Code and other AI agents. It looks back
over the records you choose (email, calendar, notes, commits, past chats)
for the last 48 hours, week, month or year, and opens one page in your
browser:

- an award for one win, named literally
- a badge for the period, such as "This month you were The Teacher", counted
  from your records and left off when they are thin
- every win with its date and the record behind it
- a sourced figure or two showing how common a win is
- two questions for you to answer
- a share card that leads with your own words and your photo, which you can
  restyle (size, colours, lettering, logo) and
  download for Instagram, LinkedIn, Bluesky or X

## Install

```
git clone https://github.com/andersthemagi/celebrate-me ~/.claude/skills/celebrate
```

Then type `/celebrate` in Claude Code. Other agents that read skill folders
can use the same folder. `build.py` needs Python 3.8 or later and nothing
outside the standard library.

To see the page before running it on yourself:

```
python3 build.py example.json
```

## What it reads and where it goes

- The agent reads only the sources you pick when it asks. What it reads goes
  to your AI model's provider, like anything else you do with that agent.
- The page is a file on your computer. Nothing is uploaded or posted for
  you. Your photo and card settings stay in your browser.
- When the page opens it loads fonts from Google Fonts and one image-export
  library from jsDelivr. Those requests carry none of your data.

## How it works

The agent writes a data file. `build.py` does
the rest the same way on every model: it checks the data, counts the badge
type, fills `award.html` and opens it.

```
python3 build.py celebrate-data.json          # check, build, open
python3 build.py celebrate-data.json --check  # check only
python3 build.py --types                      # list the 23 badge types and the icons
```

A mid-size model is enough; most of the work is reading records and
following rules. Small and open-weight models work too (tested on GLM 5.3
Flash, Gemma 4 and GPT-OSS 120B on 8 December 2026): read `build.py`'s
warnings and check their wording yourself. The agent needs web search for the context figures and
skips them without it.

## Make your own badge

Add one line to `types.json`:

```json
{ "key": "baker", "name": "The Baker", "icon": "star", "counts": "loaves, cakes, things that rose" }
```

`icon` is any icon listed by `python3 build.py --types`. To draw your own,
give the type a new `icon` name and an `svg` field: shapes on a 64 by 64
grid, with `class="a"` for the main colour, `class="f"` for white and
`class="l"` for a line. The badge picks up the card's colours, so it
matches the rest.

```json
{ "key": "baker", "name": "The Baker", "icon": "loaf", "counts": "loaves, cakes, things that rose",
  "svg": "<path d='M10 40c0-14 10-22 22-22s22 8 22 22v8H10z' class='a'/><path d='M22 26l4 8M32 24v10M42 26l-4 8' class='l'/>" }
```

## What it is not

It is a reflection exercise. It is not therapy, a diagnosis or health
advice. The research behind each design choice is in `EVIDENCE.md`,
including where the evidence is weak.

## Files

| File | What it is |
|---|---|
| `SKILL.md` | the steps the agent follows |
| `example.json` | a made-up year, ready to build |
| `build.py` | checks the data, picks the type, builds and opens the page |
| `award.html` | the page and share card |
| `types.json` | the 23 badge types and what each one counts |
| `EVIDENCE.md` | sources |
| `tests/` | seven made-up people to try the skill on |

MIT licence. Made by Andrés of [Red Mage](https://redmage.cc).
