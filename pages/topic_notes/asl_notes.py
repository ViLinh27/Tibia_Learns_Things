import streamlit as st
#from pathlib import Path
from functionality import read_markdown_file

st.title("American Sign Language Notes")

st.write("Click on any part of the table of contents below to open up a topic to read about.")

st.header("Table of Contents")

notes01 = read_markdown_file("pages/topic_notes/markdown/asl/01_asl_basicIntro.md")
notes02 = read_markdown_file("pages/topic_notes/markdown/asl/02_asl_alphabet.md")
notes03 = read_markdown_file("pages/topic_notes/markdown/asl/03_asl_smalltalk.md")
notes04 = read_markdown_file("pages/topic_notes/markdown/asl/04_asl_questions.md")
display_page = ""

#button links
if st.button("1: ASL Intro: Basic Introduction"):
    display_page = notes01
if st.button("2: ASL Alphabet"):
    display_page = notes02
if st.button("3: ASL Small talk"):
		display_page = notes03
if st.button("4: ASL Questions"):
       display_page = notes04
       
#what makes the markdown show up:
#st.markdown(notes01, unsafe_allow_html=True)
st.markdown(display_page, unsafe_allow_html=True)

if st.button("Close Notes"):
    display_page = ""