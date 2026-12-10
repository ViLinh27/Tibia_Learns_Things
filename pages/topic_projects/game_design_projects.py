import streamlit as st 
from functionality import read_markdown_file

st.title("Game Design Projects")

st.header("Table of Contents")

md_path_01 = "pages/topic_projects/markdown/gamedesign/001_TxtBasedGame_Miab.md"
gdProj1 = read_markdown_file(md_path_01)

md_path_02 = "pages/topic_projects/markdown/gamedesign/002_TxtBsedGame_MuseumHeist.md"
gdProj2 = read_markdown_file(md_path_02)

md_path_03 = "pages/topic_projects/markdown/gamedesign/003_ClearTheTarotDungeon.md"
gdProj3 = read_markdown_file(md_path_03)

display_page = ""

if st.button("1: Text Based Adventure Game: Madness In a Bottle"):
    display_page = gdProj1
if st.button("2: Text Based Adventure Game: Museum Heist"):
    display_page = gdProj2
if st.button("3: Text Based Adventure Game: Clear The Tarot Dungeon"):
    display_page = gdProj3
st.markdown(display_page,unsafe_allow_html=True)

if st.button("Close Project"):
    display_page = ""