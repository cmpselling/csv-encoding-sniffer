"""Check a small CSV or JSON file locally, without printing its contents."""

import argparse
import codecs
import csv
import io
import json
import sys
from pathlib import Path


def decode(data):
    if not data or b"\0" in data:
        raise ValueError("empty file or NUL byte")
    if data.startswith(codecs.BOM_UTF8):
        return "UTF-8 BOM", data.decode("utf-8-sig")
    if data.isascii():
        return "ASCII", data.decode("ascii")
    try:
        return "UTF-8", data.decode("utf-8")
    except UnicodeDecodeError:
        return "CP932", data.decode("cp932")


def reject_constant(_):
    raise ValueError("non-standard JSON number")


def check(data, suffix):
    encoding, text = decode(data)
    if not text.strip():
        raise ValueError("no content")
    if suffix.lower() == ".json":
        json.loads(text, parse_constant=reject_constant)
        return f"{encoding} | JSON OK"

    rows = csv.reader(io.StringIO(text, newline=""), strict=True)
    width = count = 0
    for row in rows:
        if not row:
            continue
        count += 1
        if count == 1:
            width = len(row)
        elif len(row) != width:
            raise ValueError(f"record {count}: expected {width} fields, got {len(row)}")
    return f"{encoding} | CSV records={count} fields={width}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help=".json for JSON, otherwise comma-separated CSV")
    path = parser.parse_args().file
    try:
        print(check(path.read_bytes(), path.suffix))
    except OSError:
        print("error: cannot read file", file=sys.stderr)
        return 2
    except UnicodeDecodeError:
        print("error: cannot decode as UTF-8 or CP932", file=sys.stderr)
        return 1
    except (ValueError, csv.Error, RecursionError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
