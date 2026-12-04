#!/usr/bin/env python3
"""Entrypoint for the "Sum up 3 December's world news in one image" entry.

The poster is drawn by build_poster.py in the same directory: importing it
runs the drawing code and saves a 1024x1024 PNG. This wrapper only makes
that module importable from here and reports what was written.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import build_poster  # noqa: F401  (importing runs the drawing code)

print("saved", build_poster.out)
print("bytes:", os.path.getsize(build_poster.out))
