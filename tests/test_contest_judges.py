"""Protect isolated installs and bilingual scoring scales across prompt builds."""
import unittest
from pathlib import Path

from scripts import build_portable_prompts as builder

ROOT = Path(__file__).resolve().parents[1]
WEIGHTS = {
    "evaluate-international-speech-contest": [15, 10, 25, 10, 10, 10, 10, 10],
    "evaluate-humorous-speech-contest": [15, 10, 15, 15, 10, 10, 10, 10, 5],
    "evaluate-table-topics-contest": [30, 25, 15, 15, 10, 5],
    "evaluate-evaluation-contest": [40, 30, 15, 15],
}


class ContestJudges(unittest.TestCase):
    def test_standalone_scales_and_embedded_guides(self):
        catalog = {item["id"]: item for item in builder.CATALOG["skills"]}
        self.assertEqual(set(builder.CONTEST_JUDGES), set(WEIGHTS))
        for name, weights in WEIGHTS.items():
            item = catalog[name]
            self.assertFalse(item["requires"] or item["recommends"])
            scales = {}
            for lang in ("en", "zh"):
                with self.subTest(skill=name, lang=lang):
                    file = f"contest-judging.{lang}.md"
                    guide = (ROOT / "references" / file).read_text()
                    copy = ROOT / "skills" / name / "references" / file
                    self.assertEqual(copy.read_text(), guide)
                    prompt = builder.build_prompt(item, lang)
                    self.assertEqual(prompt.count(guide.strip()), 1)
                    rows = [line.strip("|").split("|") for line in prompt.splitlines()
                            if line.startswith("| ") and line.split("|")[2].strip().isdigit()]
                    self.assertEqual([int(row[1]) for row in rows], weights)
                    scales[lang] = [row[1:] for row in rows]
            self.assertEqual(scales["en"], scales["zh"])
