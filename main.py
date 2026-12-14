#!/usr/bin/env python3
"""Print one honest excuse for missing a deadline.

The excuse admits the real reason work stalls at the finish line:
sending it means someone will actually read the 1:47 a.m. paragraph.
"""

import os

LINE = (
    "Sorry, I kept it at 98% for six days because 100% meant you'd "
    "actually read the paragraph I wrote at 1:47 a.m."
)


def main() -> None:
    # Deterministic by design: the same excuse, every run, no network.
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    else:
        print(LINE)


if __name__ == "__main__":
    main()
