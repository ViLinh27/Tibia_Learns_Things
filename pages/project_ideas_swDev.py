import streamlit as st
from functionality import read_markdown_file

st.title("Software Development Project Ideas")
st.write("This catalogues software development project ideas" \
"which means apps and things outside of games." \
" This page will motivate me to review more fundamentals from my graduate studies.")

# st.divider()

# st.header("Software Development")

st.divider()

st.subheader("1. Screen Time Measuring Web App")
st.write("The goal of this app is just data display." \
"This app would allow users to enter in their daily screen time on their phones. " \
"From that, there will be a graph to track daily screen time over time. " \
"I think it'd be funny to include this option: if the user's screen time is 8 hours or more, " \
"the app will give the user a list of hobbies to try. Streamlit will be a convenient library for data " \
"display, but the tedious part will making the app look cute.")
screenTime = read_markdown_file("pages/project_idea_planouts/swdevapps/01_screenTime.md")
if st.button("Planning the screen time app"):
    st.markdown(screenTime, unsafe_allow_html=True)
    if st.button("Close Project"):
        st.markdown("",unsafe_allow_html=True)

st.divider()

st.subheader("2. Quest Cam App")
st.write("This is inspired by Paul Lagier's questcam project (on youtube). " \
"The goal would be the app would give you a quest, and you can upload photos to each quest " \
"to complete it. I don't know yet if the quest should be given on command (like at the press of a button) or it gives you a daily one yet. " \
"It could have a gallery to see past quest and their desginated photos. " \
"I'm also still debating on what language to use. Should it be electron, godot, or streamlit? Or even something else. ")

st.divider()

st.subheader("3. Tibia World Website")
st.write("Modeled after NeoPets? Maybe call it Tibia Land. Wesley Anna has a video on her site project on youtube (she called it Wesley's world)." \
" My corner of the internet basically. React or Vanilla? Should it be a globe that takes you to different locations? Say art museum for example" \
" for art portfolio or instagram links. Arcade can be where I put my games. Lab can be my github. Maybe a town would be better?")

st.divider()

st.subheader("4. Gacha Character Organizer")
st.write("This is more of a project focused on Anh's (my sister) interests but I thought it'd be good to record" \
"it here in case the idea gets lost to the aether (I have it recorded elsewhere but here makes for a convenient place to look back on). The purpose" \
" of this app si to organize characters by what game they're from and what star rating. Gacha games involve a degree of chance so this is for players to categorize the characters" \
" they won in a more efficient better. If Anh ever picks this project up, it could be a good way to learn streamlit. There could " \
"be a section for weapons/ accessories too.")

st.divider()

st.subheader("5. Rat version Neko Atsume Clone")
st.write("I wasn't sure whether to put this under games or software but the original app this idea is spoofing is idle app that requires" \
" the user to get off the app and come back so any \"gameplay\" is minimal. Anyway, this will need research " \
"into rat care an rat facts to be an accurate clone of Neko Atsume (by Hit Point I believe)")

st.divider()

st.subheader("6. Art market prep web app")
st.write("This is currently going through a work in progress. The goal of this app is to help people who participate in art markets and craft markets to plan " \
"their events better. This applies to both vendors and event organizers. There are sections to organize vendors on whether they are approved to markets an artist has" \
" applied to. I have bugs in it at the moment so this will be a process to get rid of them...")

st.divider()

st.subheader("7. Tarot reading / journaling web app")
st.write("This original concept is from my sister Anh, who introduced me to an app she uses called Cute Tarot by a web developer Diana Lopez." \
" There are some issues with the app we hope to address in this collaborative effort. The goal of this app projet is similar to Cute Tarot. " \
"It will allow the user to do simple tarot readings (the one card and three card spread) and record their readings. Like Cute Tarot, Anh and I hope to include " \
"a reference guide for the meanings of the cards (and readings). There will ideally be three pages: The readings, the record and the reference. " \
"To address some negative reviews on Cute Tarot, we hope to include reversed cards in the readings for a more complete experience with the cards." \
"As this project will be a collaborative effort with my sister, we will share the github repo accordingly.")
tarotplanout = read_markdown_file("pages/project_idea_planouts/swdevapps/07_tarotJournalApp.md")
if st.button("Planning the Tarot app"):
    st.markdown(tarotplanout, unsafe_allow_html=True)
    if st.button("Close Project"):
        st.markdown("",unsafe_allow_html=True)

st.divider()

st.subheader("8. OC Tinder style match up app")
st.write("The original concept is from @pop_shop_packs on threads. The idea is an app similar to Tinder." \
" Where you can upload OC profiles and swipe on other people's OC profiles and if you match you can draw eachother's " \
"OCs. You could get points for every drawing you do (like art fight).")
ocplanout = read_markdown_file("pages/project_idea_planouts/swdevapps/08_octinderapp.md")
st.write("I've made a project plan out here:")
if st.button("Project Plan Out for the Tinder Clone"):
    st.markdown(ocplanout, unsafe_allow_html=True)
    if st.button("Close Project"):
        st.markdown("",unsafe_allow_html=True)
    
st.divider()
