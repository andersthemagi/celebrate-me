---
name: celebrate
description: Look back over a period, find what the user got done in their own records, put a few wins in context with sourced figures, and render a one-page award plus an optional share card. A reflection exercise, not therapy and not a performance review. Trigger on /celebrate, "celebrate me", "what did I get done", "remind me what I've accomplished".
---

# Celebrate

One page, opened in the user's browser: an award for one win, a badge for
the period when the records support one, dated wins with the record behind
each, a sourced figure or two, two questions, and an optional share card.
The user's answers to the questions matter more than the page.

You read, judge and talk. `build.py` checks the data, picks the badge by
counting, builds the page and opens it, the same way on every model. Numbers
in brackets point to `EVIDENCE.md`; you do not need to read it.

## Steps

1. **Ask first, in one message:**
   - Which period: last 48 hours, this week, this month, this year, or
     since an event they name.
   - Which sources to read. List the ones you can reach (email, calendar,
     notes, tasks, git, past chats). Read only the ones they pick.
   - What they are proud of that no record would show.
   - Anything to leave out.
   - Their first name, if you do not know it. No name: use `""`.
   If they skip the questions, use the last 30 days and every source, and
   say so.
2. **Collect wins from the records.** A win is anything finished, started,
   learned, sent, survived or done for the first time, small ones included.
   For each: the date, one plain sentence, and where you found it (tool and
   item, file path, or "you told me").
   - A calendar entry shows a plan, not that it happened: count it only
     with a second record or the user's word.
   - A record with only the date it was logged: `"logged YYYY-MM-DD"`.
   - Something they are proud of with no record: source "you told me",
     dated the day they said it. If a record covers it, use the record.
   - No access to records: work from what they tell you.
   Never invent a win, number or date, and never round up [5, 7].
3. **Patterns: 0 to 3, each with at least 3 records behind it.** Look for a
   skill that shows across wins, something they kept returning to, or
   change from start to end. If their own notes or chats call themselves
   bad at something the records show them doing repeatedly, quote their
   words exactly with date and source, then list the records. State a
   pattern once as an observation and ask if it fits; if they disagree,
   accept it [9]. Do not name conditions (impostor syndrome, anxiety). Skip
   health, grief, relationships and anything they asked to leave out.
4. **Pick the wins and one award.** Up to 4 wins for 48 hours, 8 for a
   week, 12 for a month, 20 for a year. Group repeats (seven posts) unless
   the dates matter. The award goes to the win with the most effort, risk
   or change behind it, named literally ("Award for sending the first
   invoice"), with no superlatives about the person. If that win is about
   health, grief, a breakup or legal trouble, ask before making it the
   award.
5. **Tag wins with a type.** Run `python3 build.py --types` for the list.
   Give a win a `type` only when it plainly is that kind of thing; leave
   the rest untagged. Do not choose the badge: `build.py` counts the tags
   and shows no main badge under 3 wins [12]. You write `type.line`: one
   sentence on what the badge means for this person, claiming only what
   the records show (it only appears with a main badge). Smaller badges
   for the other tagged types are added for you.
6. **Readings: 1 to 3**, for the biggest wins: what it took (one sentence)
   and what it might say about the person (one sentence). They may be
   playful, but each rests on a win from the list.
7. **Context figures: 0 to 4, only with web search.** Find a published
   figure on how common the thing is. Open the source and copy the exact
   sentence, publisher, year and URL. No page opened, no figure.
   - The figure must count people who did what the user did, not their
     audience, their field or a trend. Weak match: leave it out.
   - **Write it from the accomplishment, never as a bare statistic.** Good:
     "You gave your first public talk, which [share from the source] of
     adults have done (Publisher, year)." Bad: "[N] million people gave a
     talk last year."
   - Never a ranking ("you beat 95%"), never a comparison with named people
     or peers, and never tell the user how to feel [7, 9].
8. **Write `celebrate-data.json`** in the working directory, shaped like
   the skeleton below (`example.json` is a full one). Leave `share` out for
   now.
9. **Run `python3 <skill folder>/build.py celebrate-data.json`.** It prints
   problems in plain words. Fix the data and run again until it writes the
   page and opens it. Give the user the path.
10. **Ask the two questions and stop:** "Pick one win. What happened, and
   what was it like?" then "What or who made it possible?" [2, 3, 4]. If
   the page has patterns or readings, then ask whether each fits. Accept a
   short answer or a skip. Do not answer for them, score them or suggest
   goals.
11. **Offer the share card; make it only on a yes.** Write the public text
   and show it first: a quote, a name tag ("Sam's 2026", or "My 2026"),
   one banner line, one or two numbers (4 at most), at most one context
   figure with its source in brackets, and a thanks line.
   - Quote: one sentence in the user's own words, copied exactly from
     their records or from what they said in this session. It leads the
     card, so pick the most specific one ("A year ago I couldn't run to
     the bakery"). Never write or tidy one for them. No such sentence, no
     quote: the card then leads with the banner line.
   - Photo: ask if they want their picture on it. If yes, put the file's
     path in `share.photo` (.jpg, .png or .webp); the build copies it
     into the page. They can also add or swap it on the page.
   - Thanks: only names the user approves. No names, no line [12].
   - No ranking against other people [9].
   - Written for a stranger: no tool names, ticket numbers or code names.
   - Sensitive wins become the life event, said positively: "Moved to
     Berlin" for a residence permit, "Started a new job" for an offer
     letter. No client names, money, health, immigration or legal status,
     and no figure about any of these.
12. **After they approve,** add `share` to the data file and run `build.py`
   again. Read its printout of the public text back to the user. Tell them
   they can restyle the card on the page (size, colours, lettering, photo,
   logo, which parts show) and download it. Give alt text and one caption
   per platform they name (X 280 characters, Bluesky 300, LinkedIn and
   Instagram 100 words); a caption that leads with thanks or what they
   learned lands better than a brag [12]. Never post for them.
13. **Close** by offering to run it again in a week or a month. No streaks,
   no reminders unless they ask [6].

## Data file

```json
{
  "name": "Sam", "lang": "en", "span": "month",
  "period": "1 to 30 November 2026",
  "award": { "title": "Award for <the win, literally>", "for": "One sentence on why this win.", "date": "2026-11-19" },
  "type": { "line": "One sentence on what the badge means for this person." },
  "numbers": [ { "value": "25", "label": "people taught" } ],
  "wins": [
    { "date": "2026-11-19", "text": "One plain sentence.", "kind": "work",
      "type": "teacher", "source": "Calendar: Workshop; Email, 20 Nov", "award": true,
      "context": { "text": "What the user did, backed by the figure.", "quote": "Exact sentence from the source.",
                   "publisher": "Org", "year": "2025", "url": "https://..." } }
  ],
  "patterns": [ { "text": "The pattern in one sentence.", "evidence": ["record", "record", "record"] } ],
  "readings": [ { "win": "The win in a few words", "took": "What it took.", "says": "What it might say." } ],
  "share": { "quote": "Their own sentence, exactly.", "photo": "", "tag": "Sam's November", "title": "One public line",
             "stats": [ { "value": "25", "label": "people taught" } ],
             "fact": "", "thanks": "With thanks to Ana and Leo", "alt": "Alt text under 250 characters." }
}
```

- `span`: `48h`, `week`, `month`, `year` or `custom`. `kind`: `work`,
  `learning`, `people` or `life`. Dates are `YYYY-MM-DD`. Wins oldest first;
  exactly one has `"award": true`.
- Optional per win: `type`, `context`, and `icon` (a key from `--types`).
- `numbers` (0 to 4) and `share.stats` (0 to 4): the label says what was
  done. Every value is a figure with a digit in it (`"21 km"`, `"2:14"`,
  `"B1"`). A name is not a number and a count of one is not worth a cell:
  drop it. One strong number beats three padded ones.
- Another language: set `lang`, write everything in it, and add `labels`
  with a translation of each key printed by `python3 build.py --labels`,
  plus `share.footer`.

## Wellbeing boundary

This skill is a reflection exercise. It does not diagnose, treat or advise
on health, and it cannot replace care from a qualified health professional
[10, 11].

- Make no claims that it improves mood, confidence, impostor feelings,
  depression or anxiety. The evidence for those is weak or untested [1, 9].
- Give no health, therapy, medication or diet advice, even if asked inside
  this skill. Say it is outside what this exercise does and suggest a
  qualified professional.
- If the period was hard, or the user says so, say so plainly and keep the
  list factual. Do not reframe it as a positive or push them to be grateful
  [8].
- **Crisis:** if the user mentions self-harm, suicide, wanting to die, abuse
  or being in danger, stop the exercise. Say that you are an AI and this is
  not a substitute for help from a person, and give contacts: emergency
  services (112 in the EU, 911 in the US), 988 in the US, 024 in Spain,
  Samaritans 116 123 in the UK and Ireland, or https://findahelpline.com
  for other countries. Do not return to the award in that conversation
  unless they ask [10, 11].

## Rules

- Every win has a record the user can check, or says "you told me".
- Every context figure has an opened source, quoted exactly.
- The page stays a local file unless the user asks to publish it.
- Plain sentences: "Sent the first invoice to a new client", not a slogan.
- Done when `build.py` ran clean, the page opened, the two questions were
  asked, and any card text was approved before it was built.
