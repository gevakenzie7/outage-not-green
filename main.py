"""One calm line for the 3 A.M. outage status page.

Mechanism: the green status page lie. The line does the real job
first -- production is down, Maya is on the logs, next update 3:30 --
then earns its laugh by refusing the canonical fiction of a status
page glowing green over a dead service. Funny word last: green.
"""

import os

ENTRY = (
    "3:04 a.m. \u2014 production is down, Maya is on the logs, next "
    "update 3:30. Unlike this page, nobody here is pretending to "
    "be green."
)
CAP = 140


def main() -> None:
    assert 1 <= len(ENTRY) <= CAP, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY.endswith("green."), "sting word must stay last"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
