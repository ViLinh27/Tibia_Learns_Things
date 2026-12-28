import streamlit as st
#from pathlib import Path
from functionality import read_markdown_file

st.title("Italian Language Notes")

st.write("Click on any part of the table of contents below to open up a topic to read about.")

st.header("Table of Contents")

md_path_01 ="pages/topic_notes/markdown/italian/01_wordsFromBluey.md"
notes01 = read_markdown_file(md_path_01)

md_path_02 = "pages/topic_notes/markdown/italian/02_ListeningPractice_Valentina.md"
notes02 = read_markdown_file(md_path_02)

md_path_03 = "pages/topic_notes/markdown/italian/03_ListeningPractice_Valentina02.md"
notes03 = read_markdown_file(md_path_03)

display_page = ""

#button links
if st.button("1: Words from Bluey"):
    display_page = notes01
if st.button("2: Listening Practice with Valentina"):
		display_page = notes02
if st.button("3. Listening Practice with Valentina 02"):
		display_page = notes03

#what makes the markdown show up:
#st.markdown(notes01, unsafe_allow_html=True)
st.markdown(display_page, unsafe_allow_html=True)

if st.button("Close Notes"):
    display_page = ""