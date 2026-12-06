import streamlit as st

from Tokens import TOKENS
from Automata import tokenize
from PrintLogic import build_all   # <- rename to whatever your visualization file is called

st.set_page_config(page_title="Lexer & Automata Visualizer", layout="wide")
st.title("Lexical Analyzer & Automata Visualizer")


@st.cache_resource
def get_machine():
    # built once; the automata don't depend on the input text
    return build_all(TOKENS)


machine = get_machine()

DEFAULT_CODE = "if x1 else y\nelse if2"

# ---------- input ----------
st.subheader("Source code")
code = st.text_area("Type or paste a block of code", value=DEFAULT_CODE, height=180,
                    label_visibility="collapsed")

uploaded = st.file_uploader("...or upload a text file", type=["txt"])
if uploaded is not None:
    code = uploaded.read().decode("utf-8")
    st.code(code)

# ---------- tokens ----------
tokens = tokenize(machine["mini"], code, TOKENS)
errors = [t for t in tokens if t["token"] == "ERROR"]

st.subheader("Tokens")
if errors:
    st.warning(f"{len(errors)} unrecognized character(s) found.")
else:
    st.success(f"{len(tokens)} token(s), no errors.")

st.dataframe(tokens, use_container_width=True, hide_index=True)

# ---------- automata ----------
st.subheader("Automata")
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