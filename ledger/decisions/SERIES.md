# Decisions: the series

Joe's rulings, verbatim, newest last. Written by `ledger/tools/rule.py add`; earlier rulings are in `ledger/DECISIONS_LOG.md`.

## 2026-12-29: Every occurrence coded serially, one document per code (B-0233)

Joe tested the codex by asking how many times Ahdia uses her powers. It could not count: it holds rules, numbers and turning points, not each use. Claude offered a new kind of entry; Joe corrected the framing.

**Joe, verbatim:** "No, that's not the point. You should just have enough information from the codex to just count in one document. If it appears 300 times, that's because the codex should have it coded serially each occurrence. There should be almost no computation required."

**Ruled:** Codex design principle: each code has one document in which every occurrence is coded serially, in order. Any 'how many times' question is answered by counting entries in that one document, with almost no computation. If something happens 300 times, the code's document holds 300 entries.

**Filed:** book-level
