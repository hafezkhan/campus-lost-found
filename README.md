# Campus Lost & Found — AI-Assisted Testing & Code Review

**A working lost & found system for tracking campus items, plus an investigation into how reliable AI is as a software tester and code reviewer.**

[![Live demo](https://img.shields.io/badge/▶_Live_demo-Try_it-2ea44f?style=for-the-badge)](https://hafezkhan.github.io/campus-lost-found/)

[![Tests](https://github.com/hafezkhan/campus-lost-found/actions/workflows/tests.yml/badge.svg)](https://github.com/hafezkhan/campus-lost-found/actions/workflows/tests.yml)
![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![Tests](https://img.shields.io/badge/automated_tests-9-informational)
![Bugs](https://img.shields.io/badge/real_bugs-2_found_%26_fixed-orange)

[![Campus Lost & Found preview](og.png)](https://hafezkhan.github.io/campus-lost-found/)

## Overview

The system registers lost items, searches by ID, handles claims, and saves and reloads records. It has strict validation and is protected against corrupted files: bad records are skipped, duplicates are rejected, and a missing file never wipes existing data.

ChatGPT was then put to the test in three roles, and every claim it made was checked against automated tests.

## The AI investigation

| Role | What ChatGPT did | What verification showed |
|---|---|---|
| 🔍 **Tester** | Suggested edge-case tests that widened coverage | One test was too weak to catch a real fault until it was made stricter |
| 🧾 **Witness** | Gave verdicts on three behaviour claims | Verdicts were correct, but its example code didn't match the design and would have crashed |
| 🛠️ **Code reviewer** | Found a real crash bug | The fix was confirmed by a test; an unnecessary rewrite was rejected |

### Results

- **9** automated tests
- **2** real bugs exposed and fixed
- **100%** of tests passing

> **Key takeaway:** AI makes testing broader, but every AI claim has to be verified.

### See the bugs for yourself

The [`python/before_fix/`](python/before_fix) folder keeps the code as it was before the fixes. Running the same test suite against it shows the two bugs:

```bash
cd python/before_fix && python -m pytest -q    # 2 failed, 7 passed
cd ..               && python -m pytest -q test_lost_found.py    # 9 passed
```

## System features

- **Register items** with strict validation: IDs must be positive whole numbers; name, category and location must be non-empty text
- **No duplicates:** a second item with an existing ID is refused and the original is kept
- **Claims:** every item starts as *Lost* and can be claimed once; claiming again changes nothing and reports it clearly
- **Search by ID**, with separate messages for missing and already-claimed items
- **Save & reload** records; corrupted lines are skipped and a missing file never wipes existing data

## Project structure

```
├── index.html                 # live browser demo (GitHub Pages)
├── python/
│   ├── lost_item.py           # LostItem class: one validated item
│   ├── lost_found_system.py   # LostFoundSystem class: registry, save/load
│   ├── main.py                # command-line menu
│   ├── items.txt              # sample records file
│   ├── test_lost_found.py     # pytest suite (9 tests)
│   └── before_fix/            # original code, before the 2 bug fixes
├── requirements.txt
└── .github/workflows/tests.yml  # runs the tests on every push
```

## Run it

```bash
git clone https://github.com/hafezkhan/campus-lost-found.git
cd campus-lost-found
pip install -r requirements.txt

cd python
python main.py                         # command-line system
python -m pytest -v test_lost_found.py # run the tests
```

Or just open [the live demo](https://hafezkhan.github.io/campus-lost-found/), which runs a browser version with the same validation rules.

## Skills demonstrated

Python · object-oriented design (encapsulation, `__slots__`, equality) · input validation · file handling and fault tolerance · unit testing with pytest · edge-case testing · debugging · code review · critical evaluation of AI tools · CI with GitHub Actions

## Author

Built by **Mohammed Hafez Khan**.
