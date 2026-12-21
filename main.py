"""AI Stocks or Bitcoin: One Line, One Year Out — make.fun entry.

Writes one sharp line (<=180 characters) to /output/entry.txt.
Pure stdlib, no network, deterministic.

The call: Bitcoin over AI stocks for the next 12 months. AI's leaders
are locked in a capex arms race — every winner must keep outspending
rivals on chips, power and talent just to defend its moat, so growth
leaks into costs. Bitcoin has the opposite structure: a fixed supply
with no payroll, no capex and no competitor who can print more of it.
Scarcity that cannot be outspent beats growth that must be bought
again every quarter.
"""

import os

LINE = (
    "Bitcoin will outperform AI stocks over the next 12 months: "
    "AI winners must outspend each other forever; "
    "Bitcoin's fixed supply cannot be outspent."
)

DST = "/output/entry.txt"


def main():
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert "AI stocks" in LINE and "Bitcoin" in LINE
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    with open(DST, "w", encoding="utf-8") as f:
        f.write(LINE)
    print("wrote %s (%d chars)" % (DST, len(LINE)))


if __name__ == "__main__":
    main()
