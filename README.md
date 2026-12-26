# subtitle-overlaps

Report overlapping SRT cue numbers from standard numbered blocks. Touching boundaries are allowed.

Requires Python 3.10+ and uses only the standard library. Reads one UTF-8 file or standard input into memory. No network requests or input file changes.

## Try it

```sh
python3 main.py example.txt
python3 main.py < example.txt
```

### Sample input

```text
1
00:00:00,000 --> 00:00:02,000
Hello

2
00:00:01,500 --> 00:00:03,000
World
```

### JSON output

```json
[
  [
    1,
    2,
    500
  ]
]
```

Run the tests from this directory with `python3 -m unittest`. Use `python3 main.py --help` for CLI options.
