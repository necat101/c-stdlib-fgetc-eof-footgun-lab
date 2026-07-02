# RESULTS – c-stdlib-fgetc-eof-footgun-lab

Cases: 53 / Methods: 16 / Rows: 310

Pass: 157 / Fail: 0 / Expected naive failures: 53 / Skip/Not-tested: 100

## Build

- Compiler: zig cc
- Compiler path: /tmp/zig-linux-x86_64-0.13.0/zig
- Compiler version: clang version 18.1.6 (https://github.com/ziglang/zig-bootstrap 98bc6bf4fc4009888d33941daf6b600d20a42a56)
- Compile command: `zig cc -std=c11 -Wall -Wextra -O2 /home/ubuntu/.openclaw/workspace/c-stdlib-fgetc-eof-footgun-lab/c_fgetc_eof_footgun_harness.c -o /home/ubuntu/.openclaw/workspace/c-stdlib-fgetc-eof-footgun-lab/c_fgetc_eof_harness`
- Compile time: 0.325s
- Binary size: 30712 bytes
- Python: 3.12.3
- Platform: linux

## Scope

- Network/API during benchmark: no
- Real files/corpora/secrets: no – synthetic tmpfile bytes only
- UB intentionally run: no
- Real INI/config/protocol parser: no
- Parser generator / fuzzing / sanitizers: no
- Production parser safety proven: no

