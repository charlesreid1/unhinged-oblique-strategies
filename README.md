# Oblique Strategies, unhinged

A playful prompt generator inspired by Oblique Strategies and procedural text. Instead of drawing from a fixed deck, it recombines creative operations, targets, points of view, constraints, and strange ingredients into new provocations.

The first compositional template combines 108 operations, 50 targets, 22 lenses, and 26 constraints: **3,088,800 base combinations**, before accounting for the additional choices nested inside its slots.

Three word lists are split into sub-lists that pull in different directions, and some templates draw from a single sub-list:

- **Operations:** `build_operation` (35 verbs that grow or honor), `break_operation` (36 verbs that remove or damage), and `shift_operation` (37 verbs that move or disguise). `operation` draws from all three. A duality prompt puts a build verb under its first label and a break verb under its second label.
- **Things:** `creature_thing`, `object_thing`, `place_thing`, and `idea_thing`, 22 to 26 entries each. `thing` draws from all four. Behave-like prompts take a creature, replace prompts take an object, solve-the-problem prompts take a place, and combine prompts take an idea.
- **Attributes:** `design_attribute`, `texture_attribute`, `mood_attribute`, and `time_attribute`, 22 or 23 words each. "Make it X, yet Y" pairs a design word with a mood, "How can it be both X and Y" pairs a texture with a time, and "using only X materials" takes a texture.

The grammar sorts its lines into tiers by how many distinct outputs each line can produce, and `start` draws the tiers so that lines with many slots fill most prompts and fixed sentences stay rare:

- **`long_prompt`, 10 of 17 draws:** lines with at least 1,000 outputs each, usually longer than eight words
- **`short_prompt`, 6 of 17 draws:** lines with at least 400 outputs each, usually eight words or fewer
- **`rare_prompt`, 1 of 17 draws:** `narrow_prompt` (lines with 100 to 999 outputs) twice as often as `fixed_prompt` (static sentences and lines with one small slot, under 100 outputs each)

Two draws match about once in 50,000 pairs. Put a new line in the tier that fits its output count; the tests check each tier's bounds and the match rate.

## Install

Requires Python 3 and the dependencies in `requirements.txt`.

```sh
git clone https://github.com/charlesreid1/unhinged-oblique-strategies
cd unhinged-oblique-strategies
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Run

Generate one strategy:

```sh
python runtracery.py grammars/prompt.json
```

Generate a batch, or make a draw repeatable with a seed:

```sh
python runtracery.py grammars/prompt.json --count 12
python runtracery.py grammars/prompt.json --count 5 --seed 42
```

There is a 1% chance per prompt that a hidden prompt slips into a regular draw. Summon one on purpose, or turn surprises off:

```sh
python runtracery.py grammars/prompt.json --easter-egg
python runtracery.py grammars/prompt.json --no-easter-eggs
```

Use `--help` to see all options. You can also supply a different Tracery grammar or a custom start token with `--start`.

## Web app

https://charlesreid1.github.io/unhinged-oblique-strategies/ shows one strategy at a time. `index.html` draws the strategy from `grammars/prompt.json` in the browser with [tracery-grammar](https://www.npmjs.com/package/tracery-grammar), the original JavaScript Tracery, and shows it on a random dark gradient. Refresh the page for a new strategy. The page keeps the command line's 1% chance of an Easter egg prompt.

GitHub Pages serves the repo root of `main`. To run the page locally, serve the repo root and open http://localhost:8000/:

```sh
python -m http.server 8000
```

## Test

Run the grammar, batch, repeatability, and Easter egg checks with:

```sh
python -m unittest discover -s tests
```

## Working with a prompt

Don't treat the prompt as an instruction to obey. Treat it as material to push against:

- Rewrite it as a tweet-sized provocation.
- Mix it with an example, memory, or unrelated field.
- Ask what changes if you follow it literally—or take it too far.
- Keep the part that feels wrong long enough to learn why.
