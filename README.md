# celebrate-me

Ask your AI agent what you got done, and get a merit badge for it.

<img src="docs/card.png" alt="Example share card: a merit badge reading This year I was The Climber, with three patches on a sash and the line Moved to Berlin and ran a half marathon" width="360">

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
- a share card you can restyle (photo, colours, lettering, badge, logo) and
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

The agent writes a data file (`schema.md` lists the fields). `build.py` does
the rest the same way on every model: it checks the data, counts the badge
type, fills `award.html` and opens it.

```
python3 build.py celebrate-data.json          # check, build, open
python3 build.py celebrate-data.json --check  # check only
python3 build.py --types                      # list the 12 types
```

A mid-size model is enough; most of the work is reading records and
following rules. Small models work too: check their captions and context
figures yourself. The agent needs web search for the context figures and
skips them without it.

## What it is not

It is a reflection exercise. It is not therapy, a diagnosis or health
advice. The research behind each design choice is in `EVIDENCE.md`,
including where the evidence is weak.

## Files

| File | What it is |
|---|---|
| `SKILL.md` | the steps the agent follows |
| `schema.md` | the fields of the data file |
| `example.json` | a made-up year, ready to build |
| `build.py` | checks the data, picks the type, builds and opens the page |
| `award.html` | the page and share card |
| `types.json` | the 12 types and what each one counts |
| `EVIDENCE.md` | sources |
| `tests/` | seven made-up people to try the skill on |

MIT licence. Made by Andrés of [Red Mage](https://redmage.cc).
