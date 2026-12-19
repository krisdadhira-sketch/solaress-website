# -*- coding: utf-8 -*-
"""Prefix & Suffix test (tricky level): 1 test x 20 questions, stored as test 116 (level 13 "Prefix & Suffix").
Each entry: (prompt, hint, answer, [3 wrong options]). Traps: prefixes that do not mean what they seem
(inflammable, invaluable, preposterous), the right negative prefix (il-/ir-/im-), and spelling changes
when a prefix or suffix is added (maintenance, pronunciation, occurrence).
Built into the answer bank by tools/vocab/build_prefix_suffix.py."""

TITLES = ["Prefix & suffix traps"]

TESTS = [
 [  # P1
  ("inflammable", "meaning", "easily set on fire", ["cannot catch fire", "fireproof", "slow to burn"]),
  ("invaluable", "meaning", "extremely useful or precious", ["worthless", "of little value", "not yet valued"]),
  ("___legible", "pick the negative prefix", "il-", ["in-", "un-", "dis-"]),
  ("___responsible", "pick the negative prefix", "ir-", ["in-", "un-", "im-"]),
  ("___mature", "pick the negative prefix", "im-", ["in-", "un-", "ir-"]),
  ("maintain → noun", "spelling with -ance", "maintenance", ["maintainance", "maintenence", "maintainence"]),
  ("pronounce → noun", "spelling with -ation", "pronunciation", ["pronounciation", "pronouncation", "pronunceation"]),
  ("occur + -ence", "spelling", "occurrence", ["occurence", "ocurrence", "occurrance"]),
  ("un- + necessary", "spelling", "unnecessary", ["unecessary", "unneccessary", "unnecesary"]),
  ("dis- + satisfied", "spelling", "dissatisfied", ["disatisfied", "dissattisfied", "disatisfyed"]),
  ("irresist___", "pick the suffix", "-ible", ["-able", "-eable", "-uble"]),
  ("the person who is interviewed", "-er or -ee?", "interviewee", ["interviewer", "interviewist", "interviewant"]),
  ("disinterested", "meaning", "impartial, not taking sides", ["bored, not interested", "uninformed", "unwilling to share"]),
  ("nonplussed", "meaning", "puzzled, unsure how to react", ["calm and unbothered", "not impressed", "fully satisfied"]),
  ("biennial", "meaning", "happening every two years", ["happening twice a year", "happening every year", "lasting two hundred years"]),
  ("antedate", "ante- or anti-?", "to come before in time", ["to oppose", "to cancel a date", "to delay"]),
  ("Anglophile", "-phile or -phobe?", "admirer of English culture", ["person who fears the English", "native English speaker", "student of angles"]),
  ("misnomer", "meaning", "wrong or unsuitable name", ["lack of a name", "false accusation", "friendly nickname"]),
  ("supersede", "meaning", "take the place of", ["come before", "look over", "go faster than"]),
  ("preposterous", "pre- trap: meaning", "absurd", ["happening beforehand", "prepared in advance", "placed in front"]),
 ],
]
