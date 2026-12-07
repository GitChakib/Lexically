
from Automata import all_states, split_groups, union, remove_epsilon, subset_diviser, minimize
from Tokens import letters, numbers, space, epsilon

#character sets we know by name, biggest first


KNOWN_SETS = [("Letters + Numbers", letters + numbers),
              ("Letters", letters),
              ("Numbers", numbers),
              ("Space", space)]


def describe(chars):


    if chars == epsilon:
        return "ε"

    for name, known in KNOWN_SETS:                                  
        if set(chars) == set(known):
            return name

    for name, known in KNOWN_SETS:                             
        missing = [c for c in known if c not in chars]
        if set(chars) <= set(known) and 0 < len(missing) <= 5:
            return f"{name} except " + ", ".join(repr(c) for c in missing)

    if len(chars) <= 6:                                         
        return ", ".join(repr(c) for c in chars)

    return f"{len(chars)} characters"

def is_lexeme_end(s):
    # a final state is a real "end of lexeme" unless it just continues
    # into another final state of the same token (e.g. 'e', 'el', 'els' -> ID)
    if not s.is_final:
        return False
    for chars, target in s.transitions:
        if target is not s and target.is_final and target.token_name == s.token_name:
            return False
    return True


def to_dot(start):

    def clean(text):
        return text.replace("\\", "\\\\").replace('"', '\\"')

    lines = ["digraph automaton {",
         "  rankdir=LR;",
         '  bgcolor="#000c4f";',
         '  node [shape=ellipse, width=0.6, height=0.6, fontname="Helvetica", fontsize=11, '
         'color="#ff2d7a", penwidth=2, fontcolor="#ffffff"];',
         '  edge [fontname="Helvetica", color="#ffffff", fontcolor="#ffffff"];',
         '  __start [shape=point, label="", color="#ff2d7a"];',
         f"  __start -> {start.name};"]

    states = all_states(start)

    for s in states:
        if is_lexeme_end(s):                      # <- changed from: if s.is_final:
            lines.append(f'  {s.name} [peripheries=2, label="{s.name}\\n{clean(str(s.token_name))}"];')

    for s in states:

        merged = {}
        for chars, target in s.transitions:
            merged.setdefault(target, []).append(describe(chars))

        for target, names in merged.items():
            label = "\\n".join(clean(n) for n in names)
            lines.append(f'  {s.name} -> {target.name} [label="{label}"];')

    lines.append("}")

    return "\n".join(lines)


def transition_table(start):


    states = all_states(start)

    labels = []
    for s in states:
        for chars, target in s.transitions:
            if chars not in labels:
                labels.append(chars)

    groups = split_groups(labels)

    columns = []                                                
    for g in groups:
        name = describe(g)
        while name in columns:
            name += " "
        columns.append(name)

    rows = []

    for s in states:

        row = {"State": ("→ " if s.is_start else "") + s.name,
               "Token": s.token_name if s.is_final else ""}

        for g, column in zip(groups, columns):
            target = None
            for chars, nextState in s.transitions:
                if g[0] in chars:
                    target = nextState
                    break
            row[column] = target.name if target is not None else "—"

        rows.append(row)

    return rows



def build_all(tokens):


    nfa = union(tokens)
    dots = {"NFA with ε": to_dot(nfa)}

    nfa = remove_epsilon(nfa)
    dots["NFA"] = to_dot(nfa)

    dfa, dfa_rows = subset_diviser(nfa, tokens)
    dots["DFA"] = to_dot(dfa)

    mini, mini_rows = minimize(dfa)
    dots["Minimized DFA"] = to_dot(mini)

    return {"mini": mini,
            "dots": dots,
            "dfa_table": transition_table(dfa),
            "mini_table": transition_table(mini),
            "subset_table": [{"State": r["state"], "Old states": r["old states"], "Token": r["final"] or ""} for r in dfa_rows],
            "merge_table": [{"State": r["state"], "Merged from": r["old states"], "Token": r["final"] or ""} for r in mini_rows]}