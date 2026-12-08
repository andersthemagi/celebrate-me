---
name: celebrate
description: Look back over a period, find what the user got done in their own records, put a few wins in context with sourced figures, and render a one-page award plus an optional share card. A reflection exercise, not therapy and not a performance review. Trigger on /celebrate, "celebrate me", "what did I get done", "remind me what I've accomplished".
---

# Celebrate

## Goal

One HTML page, opened for the user: an award naming one win, a type for the
period when the records support one ("This month you were The Teacher"), a
dated list of wins with the record behind each, sourced figures that show how uncommon some
wins are, two reflection questions the user answers, and an optional share card the
user can restyle and download for any feed. The user's answers to the questions matter more than the page.

Numbers in brackets point to `EVIDENCE.md`, the research behind each rule.

`build.py` does the parts that must come out the same on every model: it
checks the data, picks the type by counting, fills the page and opens it in
the browser. You do the reading, the judgement and the conversation.

## Steps

1. **Ask first, in one message.** The user chooses to run this, which is
   part of why it works [6]. Ask:
   - Which period: the last 48 hours, this week, this month, or as far back
     this year as the records go (or since an event they name). A short
     period works as a quick check on a hard day; a long one shows change.
     As a regular habit, suggest weekly or monthly; more often than weekly
     helped less [6].
   - Which sources to read. List the ones available in this session (email,
     calendar, meeting notes, task tracker, payments, git, past chats, notes
     or journal files). Read only the ones they pick.
   - What they are proud of that no record would show.
   - Anything to leave out.
   - Their first name for the page, if you do not know it. With no name,
     use `""`; never a placeholder.
   If they skip the questions, use the last 30 days and every available
   source, and say so.
2. **Collect wins from the records.** A win is anything finished, started,
   learned, sent, survived or done for the first time, small ones included.
   For each: the date it happened (if a record gives only the date it was
   logged, write "logged 14 Sep"), one plain sentence of what happened,
   and where it was found (tool and item, file path, or "you told me"). A
   calendar entry shows something was planned, not that it happened: count
   it only with a second record or the user's word. Something the user is
   proud of with no date ("getting through it") goes in as "you told me",
   dated the day they said it. Wins come from records
   and not from praise, because praise without real progress breeds cynicism
   and generic positive statements backfire for people with low self-esteem
   [5, 7]. With no access to any records, work from what the user tells
   you and mark every win "you told me".
3. **Look for patterns the user has not noticed: 1 to 3, or none.** A
   pattern needs at least 3 records behind it. Look for:
   - a skill that shows up across different wins;
   - something they kept coming back to;
   - change from the start of the period to the end;
   - if past chats, notes or journals are a source: something the user
     called themselves bad at, or complained about, that the records show
     them doing again and again. Quote their words exactly, with date and
     source, then list the records that show the opposite. Only use a
     quote that is self-criticism the records contradict; if there is none,
     leave the quote out rather than using a weaker one.
   State each pattern as an observation and ask whether it fits. If they
   disagree, accept it; do not argue. Evidence alone rarely changes how
   people judge themselves [9], so offer it once. Do not name conditions
   (impostor syndrome, anxiety). Skip complaints about health, grief,
   relationships or anything they asked to leave out. If the frustration
   was real, say so before showing the pattern. Patterns stay on the page
   and never go on share cards.
4. **Pick the wins and one award.** Up to 4 wins for 48 hours, 8 for a
   week, 12 for a month, 20 for a year; fewer when the records hold fewer.
   Several of the same thing (seven posts) are one win each only when the
   dates matter; otherwise group them. The award goes to the one win with
   the most effort, risk or change behind it. Name it literally ("Award for
   sending the first invoice"). No superlatives about the person. If that
   win is about health, grief, a breakup or legal trouble, ask before
   making it the award; they may prefer another.
5. **Tag each win with a type, or none.** `types.json` lists the 12 types
   and what each one counts (`python3 build.py --types`). Give a win a
   `type` only when it plainly is that kind of thing; leave the rest
   untagged. Do not pick the type yourself: `build.py` counts the tags,
   takes the most common one if it has at least 3 wins, names the
   runner-up, breaks a tie with the award win, and shows no type when the
   records are thin, because a label that could not have come out
   differently is a horoscope [12]. It words the type for the period, not
   the person ("This month you were") [12]. You write `type.line`: one
   sentence on what the type means for this person, claiming only what the
   records show.
6. **Write 1 to 3 readings** for the biggest wins: what it took (one
   sentence) and what it might say about the person (one sentence). Moving
   abroad took leaving the familiar; it might say they pick growth over
   comfort. A reading may be playful, close to a horoscope, but each one
   rests on a win from the list. The page labels them as readings, not
   verdicts, and you ask whether they fit.
7. **Find context for 1 to 4 wins** (1 for 48 hours, up to 4 for a
   year). Search for a published figure on how common the thing is in the wider population (how many people start a
   business, move abroad, give a talk). Open the source, copy the exact
   sentence, and record publisher, year and URL. No source page opened, no
   figure. The figure must count people who did what the user did (gave a
   talk, moved country), not describe their audience, their field or a
   related trend. If the source's own words do not say what the number
   counts, or the match is weak, leave it out. Fewer figures is fine.
   - Good: the user registered a business, and the figure says what share
     of adults run their own business. Then one sentence linking the two:
     "You registered yours in March; you are in that group."
   - Bad: the user taught a workshop for women, and the figure is the share
     of AI hires who are women. That describes the audience, not the act.
   If no figure holds up, show none and do not apologise for it.
   **Write the figure from the accomplishment, never as a bare statistic.**
   The sentence starts with what the user did and uses the figure as
   backing, on the page and on the card.
   - Good: "You gave your first public talk, which [share from the source]
     of adults have done (Publisher, year)."
   - Bad: "[N] million people gave a talk last year." That is a fact about
     the world, not about them.
   Without web search, skip this step.
   Do not tell the user how to feel ("you should be proud"); state the
   fact and let the reflection questions do the rest [7]. Frame it as context ("fewer people do this than you might
   think"), never as a ranking ("you beat 95%"), and never compare with
   named people or the user's peers [9]. Comparing with the user's own past,
   from their records, is the safer comparison [9].
8. **Write the data file and build the page.** Write
   `celebrate-data.json` in the working directory; `schema.md` lists the
   fields. Each number's label says what was done ("people taught"), and a
   count of one is not a number. Add `"span"`: `"48h"`,
   `"week"`, `"month"`, `"year"` or `"custom"`. Leave `type` out except for
   `"type": {"line": "..."}`, which is dropped if no type comes out, and
   leave `share` out for now. For a language other than English, also fill
   `labels`: translate every key of `LABELS` in `award.html`, wording
   `youWere` and `cardLead` for the period ("Este mes fuiste", "Este mes
   fui"), and write the card footer in that language.
9. **Run `python3 <skill folder>/build.py celebrate-data.json`.** It prints
   problems in plain words; fix the data and run it again until it writes
   the page and opens the browser. Give the user the path. With no Python
   on the machine: copy `award.html`, replace the JSON block by hand, pick
   the type with the rule in step 5, and open the file (`open`, `xdg-open`
   or `start`).
10. **Ask the two questions and stop.** Ask them to pick one win and replay
   it: what happened, what it was like. Then: what or who made it possible.
   Replay, not analysis, because analysing a happy memory did worse than
   replaying it in experiments [3]; crediting others matches the original exercise and
   gratitude's role in relationships [2, 4]. If the page shows patterns
   or readings, also ask whether each one fits. These come after the
   two questions, not instead of them. Accept a short answer or a skip. Do not answer for them, score them or suggest next goals.
11. **Offer the share card; make it only on a yes.** Write the public
   text and show it to the user before anything is built: a name tag
   ("Sam's 2026", or "My 2026" with no name), one banner line, up to 3
   numbers, at most one context figure written as in step 7 with its
   source in brackets, and a thanks line. Rules for that text:
   - The thanks line names the people behind the win ("With thanks to Ana
     and Leo"), only names the user approves. Ask who they would thank.
     No names, no line. Crediting others reads warmer than a plain brag
     [12].
   - No percentile or ranking against other people [9].
   - Write it for a stranger: no internal tool names, ticket or PR numbers,
     or project code names.
   - Turn sensitive wins into the life event they stand for, said
     positively: "Moved to Berlin" for a residence permit, "Started a new
     job" for an offer letter, "Ran my first half marathon" after an
     illness. Leave out client names, money, health, immigration or legal
     status, and other people's names unless the user asks for them. A
     figure about any of these stays on the page and off the card.
12. **After they approve, build the card.** Add `share` to the data file,
   with alt text under 250 characters in `share.alt`, and run `build.py`
   again. It prints the public text as the card will show it, warns about
   money, health or legal words and refuses a ranking. Read the printout
   back to the user. Tell them the card on the page can be restyled
   (size, colours, lettering, photo, logo, which parts show, including the
   credit line) and downloaded. Then give the alt text and one caption per
   platform they name (X up to 280 characters, Bluesky up to 300, LinkedIn
   and Instagram up to 100 words); if they name none, ask which. A caption
   that leads with thanks or with what they learned lands better than a
   brag [12]. The footer says AI made it, since posts should [10]. The user
   downloads and posts it themselves. Never post for them.
13. **Close** by offering to run it again in a week or a month. No streaks,
   no reminders unless they ask [6].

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

- Every win has a record the user can check, or is marked "you told me". No
  invented wins, numbers or dates, and no rounding up.
- Every context figure has an opened source, quoted exactly.
- The page stays a local file unless the user asks to publish it.
- Plain sentences: "Sent the first invoice to a new client", not a slogan.

## Done when

- `build.py` ran without errors, the page opened, and every win and figure
  on it has a source.
- The user has been asked the two questions.
- The share card, captions and alt text exist only if the user approved
  the public text.
