import streamlit as st
#from pathlib import Path
from functionality import read_markdown_file

st.title("Tamagotchi Image Display Project Report")

projectReport = read_markdown_file("pages/topic_projects/projectReports/BenchTwinProject2projectreport.md")


st.write('Disclaimer: Because this project was done in benchtwin, I had to put my custom Carray image entirely into the IDE instead of using a separate .h file. It was the best workaround I could find at the time for benchtwin')
st.markdown(projectReport, unsafe_allow_html=True)