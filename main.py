import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from helpers import LINE, validate

def main():
    ok, reason = validate(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_file = os.path.join(output_dir, "entry.txt")
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(LINE)
    if ok:
        chars = len(LINE.strip())
        words = len(LINE.strip().split())
        print(f"entry: {words} words, {chars} chars, valid")
        sys.exit(0)
    else:
        print(f"Invalid: {reason}")
        sys.exit(1)

if __name__ == "__main__":
    main()