import streamlit as st
from functionality import read_markdown_file
st.title("Game Design Notes")

st.header("Table of Contents")

md_path_01 = "pages/topic_notes/markdown/gamedesign/001_gameDesignersHandbook.md"
handbook01 = read_markdown_file(md_path_01)

md_path_02 = "pages/topic_notes/markdown/gamedesign/002_choiceOfGames.md"
cog = read_markdown_file(md_path_02)


md_path_03 = "pages/topic_notes/markdown/gamedesign/003_choiceOfGames2.md"
cog2 = read_markdown_file(md_path_03)
display_page = ""

md_path_04 = "pages/topic_notes/markdown/gamedesign/004_gameDesignersHandbook_02.md"
cog3 = read_markdown_file(md_path_04)

md_path_05 = "pages/topic_notes/markdown/gamedesign/005_gameDesignersHandbook_02-1.md"
cog4 = read_markdown_file(md_path_05)

md_path_06 = "pages/topic_notes/markdown/gamedesign/006_gameDesignersHandbook_02-2.md"
cog5 = read_markdown_file(md_path_06)

if st.button("1: Game Designer's Handbook Series- Book 01 Part 1: Definitions"):
    display_page = handbook01
if st.button("2: Choice Of Games 1- What is ChoiceScript"):
    display_page = cog
if st.button("3: Choice of Games 2- Basic Commands to Consider"):
    display_page = cog2
if st.button("4: Game Designer's Handbook Series- Book 01 Part 2: Process"):
    display_page = cog3
if st.button("5: Game Designer's Handbook Series- Book 01 Part 2: Process (continued)"):
    display_page = cog4
if st.button("6: Game Designer's Handbook Series- Book 01 Part 2: Process (continued)"):
    display_page = cog5
    
st.markdown(display_page, unsafe_allow_html=True)

if st.button("Close Notes"):
    display_page = ""

st.space()

st.subheader("Some Non-academic reading that still had useful info")
st.link_button("Reddit discussion about game loops in visual novels","https://www.reddit.com/r/vndevs/comments/fe8gy1/what_are_the_primary_and_secondary_gameplay_loops/")
st.link_button("Blog about patterns in choose your own adventure games", "https://heterogenoustasks.wordpress.com/2015/01/26/standard-patterns-in-choice-based-games/")
st.link_button("Book about the programming of games","https://gameprogrammingpatterns.com/game-loop.html")
st.link_button("Another blog about gameplay loops but in the context of text based games", "https://sorceress.games/blog/type-how-to-make-a-text-based-game-choice-loop-2026")
st.link_button("Another Reddit discussion but about gameplay loops in adventure games", "https://www.reddit.com/r/gamedesign/comments/z33dyl/gameplay_loops_in_adventure_games/")