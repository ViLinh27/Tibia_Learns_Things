import streamlit as st
from functionality import read_markdown_file

st.title("Software Development Projects")

st.header("Table of Contents")

mdpath01 = "pages/topic_projects/markdown/swdev/01_swdBookProj01.md"
oreillyproj1 = read_markdown_file(mdpath01)

mdpath02 = "pages/topic_projects/markdown/swdev/02_swdBookProj01_2.md"
oreillyproj2 = read_markdown_file(mdpath02)
displaypage = ""

if st.button("1: O'Reilly Book Ch 2 - The Bank Statements Analyzer"):
    displaypage = oreillyproj1

if st.button("2: O'Reilly Book Ch 3 - Extending the Bank Statements Analyzer"):
    displaypage = oreillyproj2

st.markdown(displaypage, unsafe_allow_html = True)

if st.button("Close Project"):
    displaypage = ""