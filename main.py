#!/usr/bin/env python3
"""Song-on-repeat entry: one track, years of replays, one drum fill."""

import os
import sys
from pathlib import Path

ON_REPEAT = (
    '"Mr. Brightside" by The Killers \u2014 3:42 of jealousy I have '
    'replayed since 2019, and I still restart it for the drum fill '
    'before "coming out of my cage" like it owes me money.'
)
MAX_LENGTH = 200


def cue_check(track_line):
    if len(track_line) > MAX_LENGTH:
        raise ValueError("line runs past the limit")
    if "The Killers" not in track_line or "2019" not in track_line:
        raise ValueError("artist and replay history must be credited")
    assert len(track_line) <= MAX_LENGTH, "line runs past the limit"
    assert "Brightside" in track_line, "the track title went missing"
    assert "drum fill" in track_line, "the restart moment went missing"
    assert "\n" not in track_line, "keep it on one line"
    return track_line


def playlist_target():
    chosen = sys.argv[1] if len(sys.argv) > 1 else None
    return Path(chosen or os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt")


def press_play():
    line = cue_check(ON_REPEAT)
    target = playlist_target()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(line.encode("utf-8"))


if __name__ == "__main__":
    press_play()
