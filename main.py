"""Emit the broken-resolution one-liner entry."""
# Records the already-broken resolution joke as a single checked line.

import os
import sys

LIMIT = 160
ENTRY = 'I swore off doomscrolling in bed; by 12:07 I was watching a stranger rank gas-station snacks like it was breaking news.'
TARGET = "/output/entry.txt"


class EntryWriter:
    def __init__(self, payload, ceiling, destination):
        self.payload = payload
        self.ceiling = ceiling
        self.destination = destination

    def run(self):
        size = len(self.payload)
        if size == 0 or not self.payload.strip() or size > self.ceiling:
            raise ValueError("entry must be 1..%d characters" % self.ceiling)
        folder = os.path.dirname(self.destination)
        try:
            os.makedirs(folder, exist_ok=True)
            with open(self.destination, "w", encoding="utf-8") as handle:
                handle.write(self.payload)
        except OSError:
            pass
        sys.stdout.write(self.payload + "\n")
        return 0


if __name__ == "__main__":
    sys.exit(EntryWriter(ENTRY, LIMIT, TARGET).run())
