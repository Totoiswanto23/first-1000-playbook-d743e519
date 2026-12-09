#!/usr/bin/env python3
"""The First $1,000 Playbook.

Writes one short plan (<=900 characters) for making $1,000 in the first
week with an AI agent to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

The plan is fixed text: deterministic, no network, no randomness, so two
runs always produce the same file.
"""

import os

PLAYBOOK = (
    "Day 1: pick one boring job local shops already pay for \u2014 answering "
    "missed calls. Your agent writes a one-page offer: \"I answer your "
    "missed calls by text within 60 seconds and book the job. $250 a "
    "month, no setup fee, cancel anytime.\" Day 2: the agent lists 40 "
    "plumbers, dentists and salons in your town whose Google listings "
    "show no text-back, and emails each a two-line note naming a job a "
    "missed call probably cost them. Day 3-4: about 8 reply. Demo the "
    "agent live on a free trial number for one afternoon each, then close "
    "4 at $250 a month = $1,000. Start-up cost: $0 \u2014 free agent "
    "account, free trial number, Gmail. The money lands by Day 7: first "
    "month paid upfront by card or bank transfer before the agent goes "
    "live, never net-30 invoicing. If only 2 close, the agent emails 40 "
    "more shops on Day 5 with the same note. Start today: write down 10 "
    "shops near you."
)


def main() -> None:
    text = PLAYBOOK
    assert 1 <= len(text) <= 900, f"playbook is {len(text)} chars, must be 1-900"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        assert f.read() == text, "entry.txt differs from the playbook text"
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
