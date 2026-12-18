# Run Results

One line per run, newest first.

- 2026-12-18: onboard 9/9 passed. Reasoning pass after adding optional Step 8 Capstan handoff (only after clean doctor, never installed unasked). Doctor and contract suite green (`python3 scripts/doctor.py && python3 -m unittest discover -s tests`).
- 2026-12-06: onboard 8/8 passed. Reasoning pass after adding optional `specs_dir`/`strategy_dir` prompt, `/tmp/plim-answers.json` path, and verbatim doctor output + verdict alignment. Filler suite green (`python3 -m unittest discover -s tests -v`).
- 2026-11-01: onboard 8/8 passed. Reasoning pass after step 7 gained the doctor verdict read-back and the completion criterion extended to match. Filler suite green in the same pass (`python3 -m unittest discover -s tests`).
- 2026-10-31: onboard 8/8 passed. Reasoning pass against SKILL.md after the start-over step was tightened to forbid a hand merge. Filler suite green in the same pass (`python3 -m unittest discover -s tests -v`).
