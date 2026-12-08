# Data file fields

What goes in `celebrate-data.json`. `build.py` checks it, works out the type
and fills `award.html`. Icon keys: the `ICONS` list in `award.html`. Type
keys: `python3 build.py --types`.

```
name        the person's first name, or "" to leave it off
lang        page language code ("en", "es"); labels are in English, so for another language
            also fill "labels" with translations of the keys in LABELS in the script
period      the period covered, in words ("1 November to 8 December 2026")
award       { title: "Award for <the win, literally>", for: one sentence on why this win, date: "YYYY-MM-DD" }
type        optional; build.py computes it from wins[].type. By hand: omit when fewer than 3 wins share a type: {
              lead: names the period, "This month you were" / "This year you were",
              name: "The Teacher", icon: one key from ICONS in the script,
              line: one sentence on what it means for this person,
              runnerUp: optional second type, "The Builder",
              evidence: 3 short lines, each a record }
numbers     0 to 4 figures taken from the sources: { value: "14", label: "invoices paid" }.
            The label says what was done. A count of one is not a number: drop it, or put the
            thing itself as the value ({ value: "Berlin", label: "moved to" })
wins        oldest first: {
              date: "YYYY-MM-DD" or "logged YYYY-MM-DD", text: one plain sentence,
              kind: "work" | "learning" | "people" | "life", type (optional): a key from types.json,
              icon (optional): a key from ICONS, source: where it was found ("Calendar: Workshop at X", "you told me"),
              award: true on the one the award names,
              context (optional): { text: what the user did, backed by the figure (never the bare statistic), quote: exact sentence from the source,
                                    publisher: "Org or authors", year: "2024", url: "https://..." }
            }
patterns    0 to 3, only with 3 or more records behind each: {
              text: the pattern in one sentence,
              said (optional): { quote: the user's exact words, source: "Chat, 12 March" },
              evidence: 3 or more short lines, each a record
            }
readings    0 to 3: { win: the win in a few words, took: what it took, says: what it might say about the person }
questions   the two reflection questions
share       add only after the user approves the public text; only text the user approved for posting; omit to show no card: {
              tag: "Sam's November", lead: "This month I was", type: "The Teacher" or "", icon: a key from ICONS,
              title: one public line, stats: 0 to 3 of { value, label }, fact: one sentence that starts with what the user did and backs it with a sourced figure
              in brackets or "", thanks: "With thanks to Ana and Leo" (only names the user approved) or "",
              footer: small text, e.g. "Made with AI from my own records",
              alt (optional): alt text for the image, under 250 characters
            }
```
