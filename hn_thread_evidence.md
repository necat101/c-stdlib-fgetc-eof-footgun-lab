# HN Thread Evidence – c-stdlib-fgetc-eof-footgun-lab

**HN ID:** 36788206  
**Title:** Simply Parse in C  
**URL:** https://news.ycombinator.com/item?id=36788206  
**Article:** https://pencil.toast.cafe/bunker-labs/simply-parse-in-c  
**Score:** 138  
**Comments:** 95  
**Author:** todsacerdoti  
**Date:** 2023-07-20

**Access method:** Hacker News Firebase API (`https://hacker-news.firebaseio.com/v0/item/36788206.json`) – HN API CLI timed out, Firebase is same underlying HN data.

**Thread summary:**

HN commenters reviewing a "Simply Parse in C" article converged on `fgetc`/EOF/char-signedness footguns:

- `fgetc` returns `int`, not `char` – must represent every `unsigned char` value (0–255) plus negative `EOF` sentinel. Storing in `char` before checking `EOF` loses information.
- Byte `0xff` can collide with `EOF` after narrowing to signed `char`.
- Char signedness is implementation-defined – plain `char` may be signed or unsigned depending on target/ABI.
- `fgetc` returns bytes as `unsigned char` promoted to `int`. On signed-char targets, byte > `SCHAR_MAX` → implementation-defined conversion (C17 §6.3.1.3). Some commenters argued close to UB territory.
- `feof` / `ferror` are post-failure state checks, NOT pre-read predictors.
- `EOF` and I/O error share the same in-band return; distinguish with `feof`/`ferror` after failure.
- `clearerr` clears both EOF and error indicators.
- `getc` may be a macro – multiple evaluation hazard.
- `ctype` macros require `EOF` or `unsigned char` values – negative `char` → UB (well-known is*() footgun).
- Compiler warnings depend on target and warning set.
- Parser state abstraction: saving state through output pointers is hard to reason about, terminator placement, token length / truncation policy, line/column tracking.
- "Just write a parser in C" is NOT enough context for safe byte-by-byte input handling.
- Parser generators, INI parsing, `scanf` vs `fgets`/`strchr` – adjacent but separate.
- Additional bugs discussed: `maxlen <= 0` buffer underrun, `maxlen > INT_MAX` infinite loop on 64-bit, `out + skipped` wraparound, error path returning 0 confusing empty file with I/O error.

Key commenters (paraphrased from Firebase API snapshot): mananaysiempre (fgetc returns unsigned char promoted to int, signed char conversion is implementation-defined per C17 §6.3.1.3), LegionMammal978 (unsigned-to-signed conversion is implementation-defined, not UB), gsliepen (maxlen <= 0 buffer underrun, maxlen > INT_MAX infinite loop, out + skipped wraparound), NobodyNada (error path returns 0, caller can't distinguish failing read from empty file), jcranmer (C-like code in parsers makes me nervous, fail-deadly).

The thread was NOT only about EOF – also parser design, abstractions, warnings, ctype, INI parsing, parser generators, readability, C stdlib ergonomics.

**Files committed:**
- `hn_36788206.json` – Firebase API snapshot (story + 31 comments, 2 levels deep, 34KB)
- `hn_thread_evidence.md` – this file

HN thread was read BEFORE writing README.md sentiment summary.
