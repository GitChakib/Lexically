import streamlit as st

from Tokens import TOKENS
from Automata import tokenize
from PrintLogic import build_all

st.set_page_config(page_title="Lexer & Automata Visualizer", layout="wide")
st.title("Lexical Analyzer & Automata Visualizer")


@st.cache_resource
def get_machine(names):
    # names is a tuple of token names; TOKENS order is kept so priorities stay the same
    return build_all([t for t in TOKENS if t.name in names])


DEFAULT_CODE = "if x1 else y\nelse if2"

# ---------- 1. input ----------
st.subheader("Source code")
code = st.text_area("Type or paste a block of code", value=DEFAULT_CODE, height=180,
                    label_visibility="collapsed")

uploaded = st.file_uploader("...or upload a text file", type=["txt"])
if uploaded is not None:
    code = uploaded.read().decode("utf-8")
    st.code(code)

# ---------- 2. find which tokens appear (using the full machine) ----------
full = get_machine(tuple(t.name for t in TOKENS))
found = tokenize(full["mini"], code, TOKENS, include_skipped=True)

used = tuple(t.name for t in TOKENS if t.name in {x["token"] for x in found})
errors = [x for x in found if x["token"] == "ERROR"]

# show whitespace characters readably: ' ' and '\n' instead of invisible text
tokens = [{**x, "lexeme": repr(x["lexeme"])} for x in found]

# ---------- 3. token table ----------
st.subheader("Tokens")
if errors:
    st.warning(f"{len(errors)} unrecognized character(s) found.")
else:
    st.success(f"{len(tokens)} token(s), no errors.")

st.dataframe(tokens, use_container_width=True, hide_index=True)

# ---------- 4. automata (built only from the tokens that appear) ----------
st.subheader("Automata")

if not used:
    st.info("No tokens recognized yet, so there is no automaton to show.")
    st.stop()

machine = get_machine(used)

tabs = st.tabs(list(machine["dots"].keys()) + ["Tables"])

for tab, (name, dot) in zip(tabs, machine["dots"].items()):
    with tab:
        st.graphviz_chart(dot, use_container_width=True)
        with st.expander("DOT source"):
            st.code(dot, language="dot")

with tabs[-1]:
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("**DFA transition table**")
        st.dataframe(machine["dfa_table"], use_container_width=True, hide_index=True)
        st.markdown("**Subset construction**")
        st.dataframe(machine["subset_table"], use_container_width=True, hide_index=True)
    with c2:
        st.markdown("**Minimized DFA transition table**")
        st.dataframe(machine["mini_table"], use_container_width=True, hide_index=True)
        st.markdown("**State merging**")
        st.dataframe(machine["merge_table"], use_container_width=True, hide_index=True)