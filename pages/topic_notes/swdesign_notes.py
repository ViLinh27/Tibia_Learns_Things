import streamlit as st
from functionality import read_markdown_file
st.title("Sowftware Development Notes")

st.header("Table of Contents")

md_path_01 = "pages/topic_notes/markdown/swdev/0001_SWDOReilly1.md"
oreillybook = read_markdown_file(md_path_01)

md_path_02 = "pages/topic_notes/markdown/swdev/0002_SWDCSharpPlayersGuide-01.md"
csharpbook = read_markdown_file(md_path_02)

display_page = ""

if st.button("1: O'Reilly's Real-World Software Development Ch 1"):
    display_page = oreillybook
if st.button("2: The C# PLayer's Guide Chapter 1"):
    display_page = csharpbook

st.markdown(display_page, unsafe_allow_html=True)
if st.button("Close Notes"):
    display_page = ""