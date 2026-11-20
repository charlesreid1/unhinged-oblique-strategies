#!/usr/local/bin/python3
import argparse
import json
import random
import tracery
from tracery.modifiers import base_english


parser = argparse.ArgumentParser()
parser.add_argument("grammar",
    help="Path to grammar json file")
parser.add_argument(
    "-s", "--start",
    default="#start#",
    help="Start token")
parser.add_argument(
    "-n", "--count",
    type=int,
    default=1,
    help="Generate this many prompts (default: 1)")
parser.add_argument(
    "--seed",
    type=int,
    help="Seed the random generator for repeatable prompts")
egg_options = parser.add_mutually_exclusive_group()
egg_options.add_argument(
    "--easter-egg",
    action="store_true",
    help="Summon a hidden prompt instead of a regular one")
egg_options.add_argument(
    "--no-easter-eggs",
    action="store_true",
    help="Disable the rare surprise prompt")


def read_json_file(path):
    """
    Read an entire file in one go.
    """
    with open(path) as f:
        return json.load(f)


def make_tracery(rules):
    """
    Instantiate and configure Tracery
    """
    grammar = tracery.Grammar(rules)
    grammar.add_modifiers(base_english)
    return grammar


def zen(s):
    print("\n\n")
    print(s)
    print("\n\n")


if __name__ == "__main__":
    args = parser.parse_args()
    if args.count < 1:
        parser.error("--count must be at least 1")

    if args.seed is not None:
        random.seed(args.seed)

    rules = read_json_file(args.grammar)
    if args.easter_egg and "easter_egg" not in rules:
        parser.error("the selected grammar does not define any Easter eggs")

    grammar = make_tracery(rules)
    for _ in range(args.count):
        if args.easter_egg:
            start = "#easter_egg#"
        elif (
            not args.no_easter_eggs
            and "easter_egg" in rules
            and random.random() < 0.01
        ):
            start = "#easter_egg#"
        else:
            start = args.start
        zen(grammar.flatten(start))
