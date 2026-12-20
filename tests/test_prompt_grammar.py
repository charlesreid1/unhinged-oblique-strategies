import json
import random
import re
import subprocess
import sys
import unittest
from pathlib import Path

from runtracery import make_tracery


ROOT = Path(__file__).resolve().parents[1]
GRAMMAR_PATH = ROOT / "grammars" / "prompt.json"
TOKEN_PATTERN = re.compile(r"#([A-Za-z_][A-Za-z0-9_]*)(?:\.[A-Za-z0-9_.]+)?#")


class PromptGrammarTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with GRAMMAR_PATH.open(encoding="utf-8") as grammar_file:
            cls.rules = json.load(grammar_file)

    def test_every_referenced_rule_exists(self):
        references = {
            match
            for entries in self.rules.values()
            for entry in entries
            for match in TOKEN_PATTERN.findall(entry)
        }
        self.assertFalse(references - self.rules.keys())

    def test_main_template_has_over_a_million_slot_combinations(self):
        dimensions = (
            "operation",
            "target",
            "lens_instruction",
            "constraint_instruction",
        )
        combinations = 1
        for dimension in dimensions:
            combinations *= len(self.rules[dimension])
        self.assertEqual(combinations, 1_430_000)

    def test_every_grammar_entry_expands_without_unresolved_tokens(self):
        random.seed(2026)
        grammar = make_tracery(self.rules)
        for rule_name, entries in self.rules.items():
            for entry_number, entry in enumerate(entries):
                with self.subTest(rule=rule_name, entry=entry_number):
                    rendered = grammar.flatten(entry)
                    self.assertTrue(rendered.strip())
                    self.assertIsNone(TOKEN_PATTERN.search(rendered))

    def test_a_quarter_of_prompts_are_short(self):
        random.seed(2026)
        grammar = make_tracery(self.rules)
        samples = [grammar.flatten("#start#") for _ in range(4000)]
        short = sum(len(prompt.split()) <= 8 for prompt in samples)
        self.assertGreaterEqual(short / len(samples), 0.25)

    def run_cli(self, *arguments):
        return subprocess.run(
            [
                sys.executable,
                str(ROOT / "runtracery.py"),
                str(GRAMMAR_PATH),
                *arguments,
            ],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
        ).stdout

    @staticmethod
    def prompts(output):
        return [line.strip() for line in output.splitlines() if line.strip()]

    def test_batch_count_and_seed_are_repeatable(self):
        first = self.run_cli("--count", "12", "--seed", "73")
        second = self.run_cli("--count", "12", "--seed", "73")
        self.assertEqual(first, second)
        self.assertEqual(len(self.prompts(first)), 12)

    def test_easter_egg_flag_summons_hidden_prompts(self):
        output = self.run_cli("--easter-egg", "--count", "8", "--seed", "7")
        prompts = self.prompts(output)
        self.assertEqual(len(prompts), 8)
        self.assertTrue(set(prompts) <= set(self.rules["easter_egg"]))

    def test_rare_surprise_can_be_disabled(self):
        seed = next(
            value
            for value in range(10_000)
            if random.Random(value).random() < 0.01
        )
        surprise = self.prompts(self.run_cli("--seed", str(seed)))[0]
        self.assertIn(surprise, self.rules["easter_egg"])

        regular = self.prompts(
            self.run_cli("--seed", str(seed), "--no-easter-eggs")
        )[0]
        self.assertNotIn(regular, self.rules["easter_egg"])


if __name__ == "__main__":
    unittest.main()
