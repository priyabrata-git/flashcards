# Architecture

- **Data first:** each topic is a JSON deck of cards; every card is a set of
  labelled facts (objective, host/when, key figures, memory trick…).
- **Quality gates:** Python audits check for filler fields, duplicated facts
  and labels that don't deliver what they promise before a build ships.
- **Quiz generation:** recap questions are generated whitelist-only — the stem
  asks exactly what the answer field contains, options are same-kind close
  traps, and a card with no safe question is skipped rather than forced.
- **Audio:** one MP3 per card reading all labelled facts, with
  pause/resume-in-place and lock-screen playback via MediaSession.
- **Sync:** accounts and stats live in a serverless backend; passwords are
  hashed server-side, never in the front end.
