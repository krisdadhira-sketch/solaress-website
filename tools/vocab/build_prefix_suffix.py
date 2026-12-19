# -*- coding: utf-8 -*-
"""Write the Prefix & Suffix test (20 tricky questions) into the answer bank as test 116.
Tests 1-115 are kept as they are. Idempotent. Run: python3 tools/vocab/build_prefix_suffix.py"""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from prefix_suffix import TESTS

bank_p = pathlib.Path(__file__).resolve().parents[2] / "netlify/functions/vocab/bank.json"
bank = json.loads(bank_p.read_text(encoding="utf-8"))[:115]
assert len(bank) == 115, "run build_solar.py and build_word_power.py first"
for t in TESTS:
    assert len(t) == 20
    out = []
    for word, pos, answer, wrong in t:
        opts = [answer] + wrong
        assert len(wrong) == 3 and len(set(opts)) == 4 and all(len(o) <= 40 for o in opts), word
        out.append({"word": word, "pos": pos, "answer": answer, "distractors": wrong})
    bank.append(out)
bank_p.write_text(json.dumps(bank, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
print("bank tests:", len(bank))
