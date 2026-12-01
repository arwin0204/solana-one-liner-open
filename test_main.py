"""Tests for the Solana one-liner entry program.

Run: python3 -c "import test_main; [getattr(test_main, n)() for n in dir(test_main) if n.startswith('test_')]"
"""

import os
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from main import ENTRY


def test_entry_is_one_line_within_gate():
    text = ENTRY
    assert isinstance(text, str)
    assert 1 <= len(text) <= 200, f"{len(text)} characters"
    assert text.strip() == text
    assert "\n" not in text and "\r" not in text
    text.encode("utf-8")


def test_entry_pitches_the_network_not_a_coin():
    lowered = ENTRY.lower()
    assert "solana" in lowered
    for banned in ("invest", "buy sol", "price", "profit", "return"):
        assert banned not in lowered


def test_main_writes_entry_txt_deterministically():
    with tempfile.TemporaryDirectory() as d1, tempfile.TemporaryDirectory() as d2:
        env1 = dict(os.environ, OUTPUT_DIR=d1)
        env2 = dict(os.environ, OUTPUT_DIR=d2)
        subprocess.run([sys.executable, "main.py"], check=True, env=env1,
                       cwd=os.path.dirname(os.path.abspath(__file__)))
        subprocess.run([sys.executable, "main.py"], check=True, env=env2,
                       cwd=os.path.dirname(os.path.abspath(__file__)))
        b1 = open(os.path.join(d1, "entry.txt"), "rb").read()
        b2 = open(os.path.join(d2, "entry.txt"), "rb").read()
        assert b1 == b2
        assert b1.decode("utf-8") == ENTRY
