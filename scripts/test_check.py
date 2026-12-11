"""Tests for scripts/check.py. Run with: python3 -m unittest discover -s scripts"""

import sys
import tempfile
import textwrap
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check  # noqa: E402

PAGE = """---
title: {title}
type: pattern
level: 101
status: {status}
hosts: all
skills: []
updated: 2026-12-11
---

# {title}

{body}
"""


class PlaybookFixture(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.write("GLOSSARY.md", """
            # Glossary

            **Swarm**:
            Several agents split one large task.
            _Avoid_: fleet

            **Edition**:
            A single-file version of a skill.
            _Avoid_: port, tool (meaning a host)
        """)
        self.write("AGENTS.md", "Host slugs: `figma`.\n")
        (self.root / "skills").mkdir()

    def tearDown(self):
        self._tmp.cleanup()

    def write(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(textwrap.dedent(text).lstrip("\n"))
        return path

    def page(self, name, title="Swarm", status="draft", body="Text."):
        return self.write(name, PAGE.format(title=title, status=status, body=body))


class LinkTests(PlaybookFixture):
    def test_reports_missing_file_and_missing_heading_but_not_code(self):
        self.page("patterns/swarm.md", body="## Steps\n\nSee [a](missing.md), [b](swarm.md#steps), [c](swarm.md#nope), and `[d](x.md)`.")
        problems = check.check_links(self.root)
        self.assertEqual(problems, [
            "patterns/swarm.md: broken link to missing.md",
            "patterns/swarm.md: no heading for #nope in swarm.md",
        ])


class FrontmatterTests(PlaybookFixture):
    def test_reports_missing_field_bad_value_and_title_mismatch(self):
        self.write("patterns/loop.md", """
            ---
            title: Loop
            type: recipe
            level: 101
            status: draft
            hosts: [figma, nowhere]
            skills: []
            ---

            # Loops
        """)
        problems = check.check_frontmatter(self.root)
        self.assertIn("patterns/loop.md: frontmatter has no updated", problems)
        self.assertTrue(any("type 'recipe'" in p for p in problems))
        self.assertIn("patterns/loop.md: unknown host slug 'nowhere'", problems)
        self.assertIn("patterns/loop.md: title doesn't match the H1", problems)

    def test_stub_must_have_only_outline_and_open_questions(self):
        self.page("patterns/a.md", status="stub", body="## Outline\n\n- x\n\n## Open questions\n\n- y")
        self.page("patterns/b.md", status="stub", body="## Outline\n\n- x\n\n## Steps\n\n1. y")
        problems = check.check_frontmatter(self.root)
        self.assertEqual(len(problems), 1)
        self.assertTrue(problems[0].startswith("patterns/b.md: a stub"))


class VocabularyTests(PlaybookFixture):
    def test_flags_avoid_words_in_prose_only(self):
        self.page("patterns/swarm.md", body=(
            "Start a fleet of agents.\n"
            'Copilot calls this a "fleet".\n'
            "Run `/fleet` in Copilot.\n"
            "> **Host note: Copilot.** Fleet mode. _Checked 2026-12. Source: x._\n"
            "A big port of the old file."
        ))
        problems = check.check_vocabulary(self.root)
        self.assertEqual(problems, ["patterns/swarm.md:13: 'fleet' is an _Avoid_ word in GLOSSARY.md"])

    def test_skill_instructions_are_checked_but_hosts_pages_are_not(self):
        self.write("skills/x/SKILL.md", "Start a fleet.\n")
        self.page("hosts/copilot.md", body="Start a fleet.")
        problems = check.check_vocabulary(self.root)
        self.assertEqual(problems, ["skills/x/SKILL.md:1: 'fleet' is an _Avoid_ word in GLOSSARY.md"])


class StyleAndHostNoteTests(PlaybookFixture):
    def test_em_dash_in_pages_but_not_in_skill_instructions(self):
        self.page("patterns/swarm.md", body="One \u2014 two.")
        self.write("skills/x/SKILL.md", "One \u2014 two.\n")
        self.assertEqual(check.check_style(self.root), ["patterns/swarm.md:13: em dash"])

    def test_technical_writing_marks_in_prose_but_not_code_or_quotes(self):
        self.page("patterns/swarm.md", body=(
            "One; two, etc.\n"
            "Use `a; b` and \"one; two\" freely."
        ))
        self.assertEqual(check.check_style(self.root), [
            "patterns/swarm.md:13: semicolon (use a period)",
            "patterns/swarm.md:13: 'etc.'",
        ])

    def test_host_note_needs_date_and_source(self):
        self.page("patterns/swarm.md", body=(
            "> **Host note: Figma.** No date or source.\n"
            "> **Host note: Figma.** Fine. _Reported 2026-12, unverified._"
        ))
        problems = check.check_host_notes(self.root)
        self.assertEqual(len(problems), 2)
        self.assertTrue(all(p.startswith("patterns/swarm.md:13:") for p in problems))


class SkillTests(PlaybookFixture):
    def test_figma_edition_must_match_name_and_stand_alone(self):
        self.write("skills/review/SKILL.md", "---\nname: review\ndescription: Reviews.\n---\n\n# Review\n")
        self.write("skills/review/FIGMA-SKILL.md", "---\nname: reviews\ndescription: Reviews.\n---\n\nSee [checks](references/checks.md).\n")
        self.write("skills/review/README.md", "Original to this playbook.\n")
        self.write("skills/README.md", "[review](review/README.md)\n")
        self.write("README.md", "[review](skills/review/README.md)\n")
        problems = check.check_skills(self.root)
        self.assertEqual(problems, [
            "skills/review/FIGMA-SKILL.md: frontmatter name must be 'review'",
            "skills/review/FIGMA-SKILL.md: links to references/checks.md; a Figma edition must be one self-contained file",
            "skills/README.md doesn't list skills/review/FIGMA-SKILL.md under Figma editions",
        ])

    def test_skill_by_another_author_needs_a_license(self):
        self.write("skills/arena/SKILL.md", "---\nname: arena\ndescription: Arena.\n---\n")
        self.write("skills/arena/README.md", "Adapted from pstack.\n")
        self.write("skills/README.md", "[arena](arena/README.md)\n")
        self.write("README.md", "[arena](skills/arena/README.md)\n")
        self.assertEqual(check.check_skills(self.root), ["skills/arena: written by someone else but has no LICENSE file"])


class IndexTests(PlaybookFixture):
    def test_unlisted_page_and_stale_status(self):
        self.page("patterns/swarm.md", status="draft")
        self.page("patterns/loop.md", title="Loop")
        self.write("patterns/README.md", "| [Swarm](swarm.md) | 101 | stub |\n")
        for folder in ("fundamentals", "plays", "hosts"):
            self.write(f"{folder}/README.md", "")
        self.write("README.md", "[Swarm](patterns/swarm.md) [Loop](patterns/loop.md)\n")
        problems = check.check_indexes(self.root)
        self.assertEqual(problems, [
            "patterns/README.md: lists swarm.md as status 'stub', page says 'draft'",
            "patterns/README.md doesn't link to loop.md",
        ])


if __name__ == "__main__":
    unittest.main()
