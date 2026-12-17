import streamlit as st
from functionality import read_markdown_file

st.title("Software Development Projects")

st.header("Table of Contents")

mdpath01 = "pages/topic_projects/markdown/swdev/01_swdBookProj01.md"
oreillyproj1 = read_markdown_file(mdpath01)

mdpath02 = "pages/topic_projects/markdown/swdev/02_swdBookProj01_2.md"
oreillyproj2 = read_markdown_file(mdpath02)
displaypage = ""

mdpath03 = "pages/topic_projects/markdown/swdev/03_swdBookProj2.md"
oreillyproj3 = read_markdown_file(mdpath03)

mdpath04 = "pages/topic_projects/markdown/swdev/04_swdBookProj3.md"
oreillyproj4 = read_markdown_file(mdpath04)

if st.button("1: O'Reilly Book Ch 2 - The Bank Statements Analyzer"):
    displaypage = oreillyproj1

if st.button("2: O'Reilly Book Ch 3 - Extending the Bank Statements Analyzer"):
    displaypage = oreillyproj2

if st.button("3: O'Reilly Book Ch 4 - The Document Management System"):
    displaypage = oreillyproj3

if st.button("4: O'Reilly Book Ch 5 - The Business Rules Engine"):
    displaypage = oreillyproj4

st.markdown(displaypage, unsafe_allow_html = True)

if st.button("Close Project"):
    displaypage = ""