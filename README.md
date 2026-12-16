# Data Classification Guide

A starter guide for sorting information by how sensitive it is, so
people know how to store it, who may see it, and how to share it.
Most data leaks are not hacks — they are a sensitive file sent to
the wrong place because nobody had labelled it.

> **Sample / Demo only.** Every category, example, and note in this
> repo is placeholder example content. It is a learning template,
> not a real company policy. Adapt it with your own categories, and
> never put real customer records, passwords, or internal documents
> in a public copy.

## What's inside

| File | What it is |
| --- | --- |
| `data-classification-guide.csv` | Classification register template (sample rows) |
| `docs/classification-guide.md` | How to classify data, step by step |
| `docs/diagram.png` | Sample classification flow diagram (demo) |
| `scripts/classification-summary.py` | Starter script: counts by level, missing owners |
| `SECURITY.md` | Security notes for this template |

## How to use it

1. Copy `data-classification-guide.csv` and replace the sample rows
   with your own data types. Keep the sample rows as a format
   reference or delete them.
2. Read `docs/classification-guide.md` and work through the four
   levels: Public, Internal, Confidential, and Restricted.
3. Run the summary script to see how many data types sit at each
   level and which ones have no owner or no handling rule:

   ```bash
   python3 scripts/classification-summary.py data-classification-guide.csv
   ```

4. When in doubt, classify one level higher and ask the owner.
   Downgrading later is easy; recalling a sent file is not.

## The four levels (in brief)

1. **Public** — safe for anyone: marketing material, published
   prices, public website content. No harm if shared.
2. **Internal** — for staff only: procedures, internal memos,
   meeting notes. Low harm if leaked, still not for outside.
3. **Confidential** — named people only: customer lists, contracts,
   salary bands. Real harm if leaked; share on a need-to-know basis.
4. **Restricted** — very few named people: passwords, bank details,
   personal ID documents. Severe harm if leaked; encrypt, log
   access, and never send by ordinary email.

## License

MIT — see `LICENSE`.
