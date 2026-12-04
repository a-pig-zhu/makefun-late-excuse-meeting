#!/usr/bin/env python3
"""Entry for make.fun bounty 'Funniest Late Excuse: One Sentence, Judged'. Prints the entry verbatim."""

ENTRY = "Sorry I'm late — my calendar invited me to a meeting with my bed and I couldn't decline."


def main() -> None:
    # flush so the line is emitted even when stdout is piped.
    print(ENTRY, flush=True)


if __name__ == "__main__":
    main()
