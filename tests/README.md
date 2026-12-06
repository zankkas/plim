# Contract tests

Checks that the kit's own rules are honoured by the files it ships.

```
python3 -m unittest discover -s tests -v
```

Eight contracts: wiki page templates carry the frontmatter `wiki/SCHEMA.md` requires; ADRs carry Status / Context / Decision / Consequences; every directive is referenced somewhere; every ADR, pattern, and skill is referenced in `README.md`; every skill's `evals/cases.md` and `cases.json` ids agree and carry `RUNS.md`; relative markdown links resolve; every template has exactly one H1.

Stdlib only. No network. Fast enough to run on every commit.
