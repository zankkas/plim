# Contract tests

Checks that the kit's own rules are honoured by the files it ships.

```
python3 -m unittest discover -s tests -v
```

Eight content contracts: wiki page templates carry the frontmatter `wiki/SCHEMA.md` requires; ADRs carry Status / Context / Decision / Consequences; every directive is referenced somewhere; every ADR, pattern, and skill is referenced in `README.md`; every skill's `evals/cases.md` and `cases.json` ids agree and carry `RUNS.md`; relative markdown links resolve; every template has exactly one H1.

`test_precommit_guard.py` proves the behavioural side: the mechanical guard
blocks trunk commits in a shared root checkout, clean merges when linked as
`pre-merge-commit`, and bulk staged deletions; allows the documented
overrides; and the contract workflow dogfoods capstan's `mode: scan`.

Stdlib only. No network. Fast enough to run on every commit.
