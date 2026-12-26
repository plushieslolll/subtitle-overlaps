"""Report overlapping SRT cue numbers from standard numbered blocks. Touching boundaries are allowed."""
import argparse
import json
import sys


def transform(text):
    import re
    def ms(value):
        if not re.fullmatch(r"[0-9]{2,}:[0-5][0-9]:[0-5][0-9],[0-9]{3}", value):
            raise ValueError("Invalid SRT timestamp")
        h,m,s,f = map(int, re.split("[:,]", value))
        return ((h*60+m)*60+s)*1000+f
    cues = []
    for block in re.split(r"\n\s*\n", text.strip()):
        lines = block.splitlines()
        if len(lines) < 2:
            raise ValueError("Incomplete cue")
        a,b = map(ms, lines[1].split(" --> "))
        if b <= a:
            raise ValueError("Nonpositive cue duration")
        cues.append((a,b,int(lines[0])))
    out, active = [], []
    for a,b,n in sorted(cues):
        active = [(end,i) for end,i in active if end > a]
        out.extend([i,n,min(end,b)-a] for end,i in active)
        active.append((b,n))
    return out


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", type=argparse.FileType("r", encoding="utf-8"),
                        default=sys.stdin, help="UTF-8 file (default: stdin)")
    args = parser.parse_args()
    try:
        result = transform(args.file.read())
        print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))
    except (ValueError, TypeError, KeyError, OSError, OverflowError) as exc:
        parser.error(str(exc))
