# Lexical Analyzer & Automata Visualizer

A Python project that builds a lexical analyzer from token definitions and shows every step of the construction: from an NFA with ε-transitions, through a DFA, down to a minimized DFA. It then tokenizes any block of code with the resulting automaton. A Streamlit interface lets you type code, see the tokens, and explore each automaton as a graph.



## Features

- **Token definitions as data**: each token is a name plus a list of `(characters, repeats)` pieces, so adding a token takes one line.
- **Full construction pipeline**, implemented from scratch:
  1. Union of all token automata with ε-transitions
  2. ε-removal (NFA without ε)
  3. Subset construction (NFA → DFA)
  4. Partition-refinement minimization (DFA → minimal DFA)
- **Longest-match tokenizer** that runs on the minimized DFA, reports line and column for every token, and marks unrecognized characters as `ERROR`.
- **Token priority**: when two tokens match the same text (for example `if` as a keyword vs. an identifier), the one listed first in `TOKENS` wins.
- **Streamlit UI** with:
  - a code box and `.txt` upload
  - a token table (whitespace included)
  - one tab per automaton: NFA with ε, NFA, DFA, Minimized DFA (each with its DOT source)
  - a tables tab: DFA and minimized-DFA transition tables, subset construction, and state merging
- **Automata built only from the tokens that appear** in the current input.

## How it works

Each token is a chain of states. Given a token like `ID = letter (letter | digit)*`, `state_maker` builds a small automaton for it. `union` joins all of them under a new start state with ε-arrows, and the pipeline above turns that into a minimal deterministic machine.

Character sets on arrows (like "all letters") are split into groups that behave identically (`split_groups`), so the machine never has to be expanded into one arrow per character.

To tokenize, the lexer walks the minimized DFA from each position, remembers the last accepting state it passed, and cuts the token there (maximal munch). That is why states such as `e`, `el`, `els` are accepting: each is a valid identifier on its own, and only a full match of `else` becomes the `ELSE` token.

> Minimization only merges states that are truly equivalent (same token, same future behavior). With unique token names, the DFA is often already minimal. To see minimization at work, give two tokens that share an ending the same name (for example `ab` and `cb` both named `X`).

## Project structure

```
.
├── Automata.py     # State class, NFA/DFA construction, minimization, tokenizer
├── Tokens.py       # Character sets, Token class, and the token definitions
├── PrintLogic.py   # Graphviz DOT output and transition tables (build_all)
├── UI.py           # Streamlit app
└── .streamlit/
    └── config.toml # Optional theme settings
```

## Getting started

**Requirements:** Python 3.9+ and Streamlit. Graphviz does not need to be installed, because the graphs are rendered in the browser.

```bash
pip install streamlit
streamlit run UI.py
```

The app opens in your browser. Type or paste code into the text box, or upload a `.txt` file.

### Run from the terminal

`Automata.py` also has a command-line entry point that reads `code.txt` and prints the tokens:

```bash
python Automata.py
```

## Defining tokens

Tokens live in `Tokens.py`. A token is a name and a list of pieces, where each piece is `(allowed characters, can it repeat?)`:

```python
letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
numbers = "0123456789"
space   = " \t\n\r"

IF    = Token("IF",   [("i", False), ("f", False)])
ID    = Token("ID",   [(letters, False), (letters + numbers, True)])   # letter (letter|digit)*
SKIP  = Token("WS",   [(space, False), (space, True)], skip=True)     # whitespace

TOKENS = [IF, ID, SKIP]   # order = priority
```

- Put keywords **before** `ID` in `TOKENS` so they win ties.
- `skip=True` marks tokens the command-line tokenizer drops (such as whitespace). The UI shows them.
- After editing tokens, restart the app (or clear Streamlit's cache) so the automata are rebuilt.

## Customizing the look

- **Graph colors and shapes**: edit the header of `to_dot` in `PrintLogic.py` (background, node outline, fonts, edge colors).
- **App theme**: edit `.streamlit/config.toml`.

## Limitations

- Tokens are sequences of character sets with optional repetition. Alternation inside a single token (like `a|b`) is not supported directly; define separate tokens with the same name instead.
- Unrecognized characters are reported as `ERROR` tokens, one character at a time.

## License

Add a license of your choice (for example MIT) in a `LICENSE` file.
