# c-stdlib-fgetc-eof-footgun-lab

Tiny, reproducible **C stdio byte-reading correctness / footgun lab** – `fgetc` / `getc` / `EOF` / char signedness / `feof` / `ferror` / bounded token scanning.

Inspired by [Hacker News thread #36788206 – "Simply Parse in C"](https://news.ycombinator.com/item?id=36788206).

## Hacker News thread access

The HN thread was read via the **Hacker News Firebase API** (`https://hacker-news.firebaseio.com/v0/item/36788206.json`) **BEFORE** writing this README. See `hn_thread_evidence.md` + `hn_36788206.json` (31 comments, 2 levels deep) committed in this repo.

## What Hacker News users were actually debating

HN commenters were reviewing a "Simply Parse in C" article about hand-written parsers. The discussion quickly converged on `fgetc` / `EOF` / char signedness footguns, not just parser architecture:

- **`fgetc` returns `int`, not `char`** – must represent every `unsigned char` value (0–255) plus a distinct negative `EOF` sentinel. Storing the result in `char` before checking `EOF` loses information.
- **Byte value `0xff` can collide with `EOF`** – after narrowing to signed `char`, `0xff` may compare equal to `-1` / `EOF`, depending on implementation-defined char signedness.
- **Char signedness is implementation-defined** – plain `char` may be signed or unsigned depending on target/ABI/compiler flags. Commenters noted that x86 typically uses signed char, but this is NOT portable, and code depending on it is brittle.
- **`fgetc` returns bytes as `unsigned char` promoted to `int`** – on a signed-char target, a byte > `SCHAR_MAX` causes implementation-defined conversion when stored in `char`, and some commenters argued this is "close to UB" territory.
- **`feof` and `ferror` are post-failure checks** – they indicate WHY a previous I/O operation failed, they are NOT predictors to check before reading. Checking `feof` before `fgetc` is a common mistake.
- **`EOF` and I/O error share the same in-band return** – `fgetc` returns `EOF` on both end-of-file AND I/O error; use `feof` / `ferror` to distinguish after failure.
- **`clearerr` clears both EOF and error indicators** – useful for synthetic stream testing.
- **`getc` may be a macro** – multiple evaluation hazard; `fgetc` is the clearer observation target for portable code.
- **`ctype` macros require `EOF` or `unsigned char` values** – passing a negative `char` (other than `EOF`) to `isdigit`/`isalpha`/etc. is UB. Cast to `unsigned char` first.
- **Compiler warnings depend on target and warning set** – diagnostics for signed/unsigned char mismatches, narrowing conversions, and EOF comparison may appear on some targets and not others.
- **Parser state and abstraction** – commenters debated whether saving local parser state through output pointers is hard to reason about, whether terminators should be written in one place, whether token builders need explicit maximum lengths, and whether hand-written parser code can be simple but still full of edge cases.
- **"Just write a parser in C" is not enough context** – safe byte-by-byte input handling requires explicit capacity, truncation policy, terminator placement, line/column tracking, and EOF/error distinction.
- **Parser generators, INI parsing, scanf vs fgets** – adjacent topics that came up but are separate from the core `fgetc`/EOF/char-signedness footgun.

Key commenters (paraphrased, see `hn_36788206.json`): discussion of `fgetc` returning `unsigned char` promoted to `int`, signed-char conversion being implementation-defined (C17 §6.3.1.3), UB vs implementation-defined behavior, `maxlen <= 0` buffer underrun, infinite loops with `maxlen > INT_MAX`, `out + skipped` wraparound, error path returning 0 (confusing empty file with I/O error), parser state reasoning, terminator placement, and target-dependent compiler diagnostics.

The HN thread was NOT only about EOF – it also discussed parser design, abstractions, warnings, ctype, INI parsing, parser generators, readability, and C standard library ergonomics.

## What this lab actually tests

- `fgetc` returns `int` – can represent all 256 unsigned char values plus negative `EOF`
- `EOF` is a negative sentinel, NOT a byte value that appears in files
- Byte `0xff` preserved when `int` return is checked before narrowing
- Byte `0xff` ambiguous after char narrowing (naive method fails)
- Signed char / unsigned char / plain char signedness – local observation only
- Storing `fgetc` in `char` before `EOF` check loses information (naive fails)
- `EOF` after all bytes consumed – `feof` true only after failed read
- `feof` false before failed read, true after
- `ferror` false on normal EOF
- `ferror` vs `EOF` distinction
- `clearerr` clears EOF indicator
- `tmpfile` synthetic byte streams
- `fread` bulk read / return count
- `fgets` line read / truncation detection
- Delimiter scan with `strchr` policy
- Bounded output – exact fit / truncation / single NUL terminator
- Parser state cursor / line and column tracking
- `ungetc` one-byte pushback
- `ctype` – EOF allowed, unsigned char cast required
- Compiler warning target dependence (NOT_TESTED)
- Parser generator / real INI / real config / real protocol parsing (NOT_TESTED)

## What this lab does NOT do

- NOT a production parser, INI parser, CLI parser, config parser, or lexer generator
- NOT a libc conformance suite
- NOT a sanitizer / fuzzer / static analyzer target
- NOT a proof that any parser design is correct for every program
- NOT a cross-compiler / ARM / x86 portability proof
- NOT a freestanding C implementation test
- NOT a parser-generator comparison
- NOT real INI / config / protocol / file-format parsing
- NO real files, credentials, network data, or downloaded corpora
- NO external libraries, parser generators (bison/yacc/flex/ragel), sanitizers, fuzzers

## Methods

1. `preserve_original_case_baseline` – preserve synthetic byte sequence before interpretation
2. `compiler_discovery_checker` – discover zig cc / cc / clang / gcc
3. `c_harness_compile_checker` – compile C harness with `-std=c11 -Wall -Wextra`
4. `fgetc_eof_policy_observer` – fgetc int return, EOF sentinel, byte 0xff handling
5. `char_signedness_marker` – record local `CHAR_MIN`/`CHAR_MAX`, simulate signed/unsigned comparison pitfalls
6. `feof_ferror_policy_marker` – feof/ferror are post-failure indicators, clearerr observation
7. `getc_getchar_scope_marker` – getc may be macro, getchar uses stdin – NOT tested
8. `bounded_token_scan_marker` – delimiter scan with int temporary, explicit capacity, one terminator path, truncation flag
9. `fread_fgets_scope_marker` – fread return count, fgets truncation behavior
10. `ctype_policy_marker` – ctype macros accept EOF or unsigned-char values only
11. `parser_state_marker` – cursor offset, line/column, delimiter found, EOF/error status
12. `portability_scope_marker` – ARM/x86/freestanding/getc-macro/FILE-internals/compiler-warnings – NOT_TESTED
13. `safety_scope_marker` – real INI/config/protocol/parser-generator/fuzzing – NOT_TESTED
14. `copy_size_timing_marker` – file sizes, timings, compiler info
15. `naive_char_eof_marker` – stores fgetc in char before EOF check, assumes char signedness portable, checks feof before reading, ignores ferror, treats truncation as success – **should fail 6 cases**
16. `external_parser_truth_not_tested_marker` – parser generators / real parsers / cross-compilers / sanitizers – NOT_TESTED

## Running

```bash
python3 -m py_compile generate_cases.py run_lab.py
python3 generate_cases.py   # 53 cases → cases.json
python3 run_lab.py         # compile + run → RESULTS.md + results_rows.csv/json
```

Compiler discovery: zig cc > cc > clang > gcc. Tested with zig cc 0.13.0 (clang 18.1.6).

## Results

Final committed state is compiler-validated with **zig cc 0.13.0**:

- Cases: 53
- Methods: 16
- Rows: 310
- **Pass: 157 / Fail: 0 / Expected naive failures: 53 / Skip/Not-tested: 100**

Naive method correctly fails cases involving: char narrowing before EOF check, byte 0xff ambiguity, feof-before-read, truncation-as-success, ctype negative char, getc side-effect, char signedness assumptions.

See `RESULTS.md` and `results_rows.csv` / `results_rows.json` for per-case/per-method details.

## Scope / Safety

This is a **toy local lab**. Synthetic `tmpfile` byte sequences only – `fake_stream`, `demo_bytes`, `synthetic_token`, `toy_delimiter`, `example_record`, `sample_section`, `fake_config_key`, `demo_line`, `synthetic_payload`, `toy_eof_case`, `fictional_parser_state`, `fake_input_cursor`, `sample_token_builder`.

No real files, no real credentials, no network, no parser generators, no fuzzing, no sanitizers. Do NOT use this as proof of production parser safety.

## References

- HN thread: https://news.ycombinator.com/item?id=36788206
- Article: https://pencil.toast.cafe/bunker-labs/simply-parse-in-c
- C fgetc: https://en.cppreference.com/w/c/io/fgetc
- C feof: https://en.cppreference.com/w/c/io/feof
- C ferror: https://en.cppreference.com/w/c/io/ferror
- C ctype: https://en.cppreference.com/w/c/string/byte/isdigit
