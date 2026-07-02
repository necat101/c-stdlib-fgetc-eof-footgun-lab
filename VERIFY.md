# VERIFY – c-stdlib-fgetc-eof-footgun-lab

Fresh-clone verification transcript.

```
$ python3 -m py_compile generate_cases.py run_lab.py
$ python3 generate_cases.py
Generated 53 cases
$ python3 run_lab.py
Compiler: zig cc @ /tmp/zig-linux-x86_64-0.13.0/zig
Version: clang version 18.1.6 (https://github.com/ziglang/zig-bootstrap 98bc6bf4fc4009888d33941daf6b600d20a42a56)
Compile: zig cc -std=c11 -Wall -Wextra -O2 /home/ubuntu/.openclaw/workspace/c-stdlib-fgetc-eof-footgun-lab/c_fgetc_eof_footgun_harness.c -o /home/ubuntu/.openclaw/workspace/c-stdlib-fgetc-eof-footgun-lab/c_fgetc_eof_harness
Compiled 30712 bytes in 0.325s
Pass=157 Fail=0 Expected_naive_fail=53 Skip=100 Rows=310
```

Harness smoke test:
```
$ ./c_fgetc_eof_harness c01
ok=1
$ ./c_fgetc_eof_harness c03
ok=1
$ ./c_fgetc_eof_harness c04
ok=0 naive_char_ff_ambiguous
$ ./c_fgetc_eof_harness c10
ok=1
```

Observations confirmed:
- fgetc returns int – byte 0xff preserved when int return checked before narrowing
- EOF negative sentinel – feof true only after failed read
- feof false before failed read, true after
- ferror false on normal EOF, ferror vs EOF distinction
- clearerr clears EOF indicator
- char signedness – local CHAR_MIN/CHAR_MAX recorded
- ctype – EOF allowed, unsigned char cast required
- bounded token scan – exact fit / truncation / single NUL terminator
- parser state – cursor / line / column tracking
- ungetc one-byte pushback

Scope confirmations:
- Network/API during benchmark: no
- Real files/corpora/secrets: no – synthetic tmpfile bytes only
- UB intentionally run: no – ctype negative char NOT_RUN, getc macro side-effect NOT_RUN
- Real INI/config/protocol parser: no
- Parser generator / fuzzing / sanitizers: no
- Production parser safety proven: no

Artifacts:
- README.md
- RESULTS.md
- VERIFY.md (this file)
- generate_cases.py
- run_lab.py
- cases.json (53 cases)
- c_fgetc_eof_footgun_harness.c
- results_rows.csv (310 rows)
- results_rows.json
- hn_thread_evidence.md
- hn_36788206.json
