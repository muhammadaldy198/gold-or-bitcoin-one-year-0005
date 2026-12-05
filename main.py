#!/usr/bin/env python3
"""Write a one-line gold-versus-Bitcoin call for the year ahead."""

from pathlib import Path

# The call rests on who keeps buying when real yields punish holders.
LINE = (
    "Gold: central banks buy through 2.9% real yields, a price-insensitive "
    "bid Bitcoin lacks as ETF money flees—even if yields stay punitive."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
