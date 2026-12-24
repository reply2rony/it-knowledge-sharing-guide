# IT Knowledge Sharing Guide

A starter, sample-only guide for sharing IT knowledge in a small
team: how to capture a fix once, write it so a colleague can reuse
it, review it, and keep it findable instead of locked in one
person's memory or chat history.

> **Sample / Demo only.** Every topic, name, and note in this repo
> is fictional placeholder content. It is a learning template, not
> a record of a real team's knowledge base. Never put real
> passwords, personal data, customer details, or internal company
> documents in a public copy.

## What's inside

| File | What it is |
| --- | --- |
| `it-knowledge-sharing-guide.csv` | Sample knowledge-article tracker with fictional rows |
| `docs/knowledge-sharing-guide.md` | Step-by-step guide to writing and reviewing articles |
| `docs/diagram.png` | Sample knowledge-sharing flow diagram (demo) |
| `scripts/knowledge-summary.py` | Starter script: summarises the tracker by category and status |
| `SECURITY.md` | Security notes for this template |

## How to use it

1. Copy `it-knowledge-sharing-guide.csv` and use one row per
   knowledge article. Keep the sample rows as a format reference
   or delete them.
2. Read `docs/knowledge-sharing-guide.md` and follow the order:
   capture, write, review, publish, then keep it updated.
3. Run the summary script to see how many articles are draft,
   published, or due for review per category:

   ```bash
   python3 scripts/knowledge-summary.py it-knowledge-sharing-guide.csv
   ```

## Notes

- Scripts here are starter learning templates, not production tools.
- Sample data only — no real company data, no invented metrics.
- Write for the next person: symptoms, cause, fix, and how to verify.
- A short article that exists beats a perfect one that never gets written.

## License

MIT — see `LICENSE`. Copyright (c) 2026 Rony Chandra Nag.
