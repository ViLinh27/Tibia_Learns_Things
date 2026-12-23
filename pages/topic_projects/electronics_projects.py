import streamlit as st
from functionality import read_markdown_file

st.title("Electronics Projects")

st.header("Table of Contents")

md_path_01 = "pages/topic_projects/markdown/electronics/1_ArduinoProjectHandbook_p00.md"
ardProj0 = read_markdown_file(md_path_01)

md_path_02 = "pages/topic_projects/markdown/electronics/2_ArduinoProjectHandbook_p01.md"
ardProj1 = read_markdown_file(md_path_02)

md_path_03 = "pages/topic_projects/markdown/electronics/3_ArduinoProjectHandbook_p02.md"
ardProj2 = read_markdown_file(md_path_03)

md_path_04 = "pages/topic_projects/markdown/electronics/4_ArduinoProjectHandbook_p03.md"
ardProj3 = read_markdown_file(md_path_04)

md_path_05 = "pages/topic_projects/markdown/electronics/5_ArduinoProjectHandbook_p04.md"
ardProj4 = read_markdown_file(md_path_05)

md_path_06 = "pages/topic_projects/markdown/electronics/6_ArduinoProjectHandbook_p05.md"
ardProj5 = read_markdown_file(md_path_06)

md_path_07 = "pages/topic_projects/markdown/electronics/7_musicplayerDisplayTutorial.md"

md_path_08 = "pages/topic_projects/markdown/electronics/8_TamagotchiPicToDisplayTutorial.md"

display_page = ""

if st.button("1: Arduino Project Handbook Volume 1- Project 0"):
    display_page = ardProj0
if st.button("2: Arduino Project Handbook Volume 1- Project 1"):
    display_page = ardProj1
if st.button("3: Arduino Project Handbook Volume 1- Project 2"):
    display_page = ardProj2
if st.button("4: Arduino Project Handbook Volume 1- Project 3"):
    display_page = ardProj3
if st.button("5: Arduino Project Handbook Volume 5- Project 4"):
    display_page = ardProj4
if st.button("6: Arduino Project Handbook Volume 1- Project 5"):
    display_page = ardProj5
if st.button("7: Music Play Pal by inovitek_3d tutorial"):
    display_page = read_markdown_file(md_path_07)
if st.button("8: \"Tamagotchi\" pic to display tutorial"):
    display_page = read_markdown_file(md_path_08)
    
st.markdown(display_page, unsafe_allow_html = True)

if st.button("Close Project"):
    display_page = ""