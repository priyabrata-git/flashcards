# 🦉 Flashcards

**Live:** https://priyabrata.fun/schemes (also /flashcards)

A minimal flashcard app for banking-exam general awareness — government
schemes, institutions, awards, sports, geography and more — with spoken
audio for every card.

## Features
- 21 topics, 1,300+ cards; 15-card sessions (10 new + 5 revision)
- 15-question recap quiz after every session, with varied exam-style formats
  (direct fact, statement-based, match-the-pair, odd-one-out)
- "Ask more questions" rounds that never repeat a question
- Every card can be read aloud; tap to flip, swipe for next
- Progress tracker (% explored) and a "Your Wrapped" summary
- Per-user login so progress syncs across devices; guests get their own blank slate

## Tech
- Single-file HTML/CSS/JavaScript, deployed on Vercel, offline-capable PWA
- Python pipeline: deck JSON → audited, linked facts → single-file build
- Pre-generated MP3 narration per card — **all 1,365 voice clips are in this repo** under `card-audio/`, one subfolder per topic
- Google Apps Script + Sheets backend for accounts/stats (endpoint private)

## What's in this repo
A cleaned showcase: architecture notes, the build script, a small sample
of the card data format, and the complete voice-audio library in `card-audio/`
(1,365 MP3s). The full deck data and backend details stay private.
