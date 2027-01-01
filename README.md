# 🦉 GK Flashcards — Banking, SSC & Railway

**Live: [priyabrata.fun/schemes](https://priyabrata.fun/schemes)**

![GK Flashcards](https://priyabrata.fun/og-flashcards.jpg)

**1,300+ general-knowledge flashcards with spoken audio, recap quizzes & progress Wrapped — for Banking, SSC & Railway exams.**

1,359 cards across 21 topics: government schemes, ministries, institutions, lakes & dams, dances, hills, national parks, Ramsar sites, GI tags, festivals, military exercises, Padma awards, organisations, Nobel prizes, crops, summits, sports, awards, census, UNESCO sites and first persons. Built for competitive-exam GK across India, specially West Bengal.

## Features
- **1,359 flashcards · 21 topics · 1,365 spoken-audio clips** — every card read aloud
- 15-card sessions (10 new + 5 revision), swipe / tap-to-flip
- **Recap quizzes** after every session — direct fact, statement, match-the-pair, odd-one-out
- "Ask more questions" rounds that never repeat a question
- **Progress Wrapped**, per-user login, progress syncs across devices; guests get their own slate
- Offline-capable PWA; voice audio downloads per topic on tap

## Tech
- Single-file HTML/CSS/JavaScript, Vercel, liquid-glass UI, dark + day modes
- Python pipeline: deck JSON → audited, linked facts → single-file build
- Pre-generated MP3 narration per card in `card-audio/` (1,365 clips)
- SEO: canonical, Open Graph / Twitter cards, JSON-LD LearningResource + FAQ, robots + sitemap (`seo/apply_seo.py`)

## Repo
Cleaned showcase: architecture, build/SEO scripts, sample data format, complete voice library. Full deck data and backend details stay private; no credentials in this repo.
