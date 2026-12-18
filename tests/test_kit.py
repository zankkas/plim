#!/usr/bin/env python3
"""Contract tests for the kit.

These check that the documented rules in wiki/SCHEMA.md, the ADR format and the
patterns are actually honoured by the files shipped. Stdlib only, no network.

Run: python3 -m unittest discover -s tests -v
"""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

FRONTMATTER_KEYS = ("domain", "type", "updated", "sources")
ADR_SECTIONS = ("status", "context", "decision", "consequences")


def read(p):
    return p.read_text(encoding="utf-8", errors="replace")


def md_files(*dirs):
    out = []
    for d in dirs:
        base = ROOT / d
        if base.exists():
            out.extend(sorted(base.rglob("*.md")))
    return out


class WikiTemplateContract(unittest.TestCase):
    """wiki/SCHEMA.md: pages carry frontmatter with domain, type, updated, sources."""

    def test_page_templates_declare_required_frontmatter(self):
        offenders = []
        for p in md_files("wiki/templates"):
            text = read(p)
            m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
            if not m:
                offenders.append(f"{p.relative_to(ROOT)}: no frontmatter block")
                continue
            body = m.group(1)
            missing = [k for k in FRONTMATTER_KEYS if not re.search(rf"^{k}\s*:", body, re.M)]
            if missing:
                offenders.append(f"{p.relative_to(ROOT)}: missing {', '.join(missing)}")
        self.assertEqual(offenders, [], "template frontmatter contract violated: " + "; ".join(offenders))


class AdrContract(unittest.TestCase):
    def test_adrs_have_required_sections(self):
        files = md_files("decisions")
        self.assertTrue(files, "no ADRs found")
        for p in files:
            text = read(p).lower()
            for section in ADR_SECTIONS:
                self.assertIn(section, text, f"{p.relative_to(ROOT)} lacks '{section}'")


class DirectiveContract(unittest.TestCase):
    def test_every_directive_is_referenced(self):
        corpus = "\n".join(read(p) for p in md_files(".") if "directives" not in str(p.relative_to(ROOT)))
        for p in md_files("directives"):
            self.assertIn(p.stem, corpus, f"directive {p.name} is never referenced")


class IndexContract(unittest.TestCase):
    """README.md is the entry point: every ADR and pattern must be reachable from it."""

    def test_every_adr_and_pattern_is_referenced_in_readme(self):
        readme = read(ROOT / "README.md")
        for p in md_files("decisions", "patterns"):
            self.assertIn(p.stem, readme, f"{p.relative_to(ROOT)} is never referenced in README.md")


class SkillContract(unittest.TestCase):
    """Every shipped skill is discoverable from README.md."""

    def test_every_skill_is_referenced_in_readme(self):
        readme = read(ROOT / "README.md")
        skills = sorted(p.name for p in (ROOT / "skills").iterdir() if p.is_dir())
        self.assertTrue(skills, "no skills found")
        missing = [name for name in skills if name not in readme]
        self.assertEqual(missing, [], "unreferenced skills: " + ", ".join(missing))


class LinkContract(unittest.TestCase):
    def test_relative_links_resolve(self):
        broken = []
        for p in md_files("."):
            for target in re.findall(r"\]\((?!https?:|mailto:|#)([^)]+)\)", read(p)):
                t = (p.parent / target.split("#")[0]).resolve()
                if not t.exists():
                    broken.append(f"{p.relative_to(ROOT)} -> {target}")
        self.assertEqual(broken, [], "broken links: " + "; ".join(broken))

    def test_readme_anchor_links_resolve(self):
        readme = read(ROOT / "README.md")
        slugs = set()
        counts: dict[str, int] = {}
        for line in readme.splitlines():
            m = re.match(r"^#{1,6}\s+(.+?)\s*$", line)
            if not m:
                continue
            raw = m.group(1).strip().lower()
            slug = re.sub(r"[^\w\s-]", "", raw).replace(" ", "-")
            n = counts.get(slug, 0)
            counts[slug] = n + 1
            slugs.add(slug if n == 0 else f"{slug}-{n}")
        anchors = re.findall(r"\]\(#([^)]+)\)", readme)
        missing = [a for a in anchors if a not in slugs]
        self.assertEqual(missing, [], "broken README anchor links: " + ", ".join(missing))


class HeadingContract(unittest.TestCase):
    def test_templates_have_one_h1(self):
        for p in md_files("templates", "wiki/templates"):
            h1 = [l for l in read(p).splitlines() if l.startswith("# ")]
            self.assertEqual(len(h1), 1, f"{p.relative_to(ROOT)} has {len(h1)} H1 headings")


class EvalParityContract(unittest.TestCase):
    """Every skill's evals/cases.json ids agree with cases.md and carry RUNS.md."""

    def test_every_skill_eval_ids_and_runs_agree(self):
        for skill in sorted((ROOT / "skills").iterdir()):
            if not skill.is_dir():
                continue
            evals = skill / "evals"
            cases_json = evals / "cases.json"
            cases_md = evals / "cases.md"
            runs_md = evals / "RUNS.md"
            self.assertTrue(cases_json.is_file(), f"{skill.name}: missing evals/cases.json")
            self.assertTrue(cases_md.is_file(), f"{skill.name}: missing evals/cases.md")
            self.assertTrue(runs_md.is_file(), f"{skill.name}: missing evals/RUNS.md")
            data = json.loads(read(cases_json))
            ids = [c["id"] for c in data["cases"]]
            md_text = read(cases_md)
            for case_id in ids:
                self.assertIn(f"**{case_id}**", md_text, f"{skill.name}: {case_id} missing from cases.md")


class DistributionAndAssets(unittest.TestCase):
    def test_plugin_manifests_parse(self):
        for rel in (
            ".claude-plugin/plugin.json",
            ".claude-plugin/marketplace.json",
            ".codex-plugin/plugin.json",
            ".cursor-plugin/plugin.json",
            ".cursor-plugin/marketplace.json",
        ):
            path = ROOT / rel
            self.assertTrue(path.is_file(), rel)
            data = json.loads(read(path))
            if "skills" in data:
                self.assertTrue((ROOT / data["skills"]).is_dir(), f"{rel}: missing {data['skills']}")
            if "components" in data and "skills" in data["components"]:
                self.assertTrue((ROOT / data["components"]["skills"]).is_dir(), f"{rel}: missing {data['components']['skills']}")
            for plugin in data.get("plugins", []):
                self.assertTrue((ROOT / plugin["source"]).is_dir(), f"{rel}: missing {plugin['source']}")

    def test_readme_assets_exist(self):
        for asset in (
            "assets/plim-mark.svg",
            "assets/plim-hero-light.png",
            "assets/plim-hero-dark.png",
            "assets/plim-session-light.png",
            "assets/plim-session-dark.png",
        ):
            self.assertTrue((ROOT / asset).is_file(), asset)


if __name__ == "__main__":
    unittest.main()
