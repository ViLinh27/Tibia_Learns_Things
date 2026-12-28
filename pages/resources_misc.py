import streamlit as st

st.title("Miscellaneous Resources by Topic")

st.write("These are resources I figured would be useful that didn't quite fit into the resource categories listed in the other pages.")

st.divider()

st.header("Electronics")

st.subheader("1. Engineer4free.com")
st.markdown("""
 * [Check out the website here](https://www.engineer4free.com)
 * covers topics from calculus to project management        
""")

st.subheader("2. Ohmie")
st.markdown("""
 * "duolingo" for electronics
 * only on IOS :-( so i can't use it
 * free for 7 days, but 29.99 USD after that annually
 * [reddit thread where people review it](https://www.reddit.com/r/ElectricalEngineering/comments/1whpwhi/ive_been_seeing_way_too_many_ads_on_ohmie_what_do/)
    * People seem to agree it's good for beginners
""")

st.subheader("3.Electronics 101 web app")
st.markdown("""
    * [electronics 101-six](https://electronics-101-six.vercel.app/)
    * Circuit simulator that includes a lesson pathway for beginners to electronics.
        * 3d modeled circuit components so feels more immersive than tinkerkad.
    * Caveat to consider: This was found on an instagram account that had clear AI slop use. This doesn't mean that the resources put out are 
            all vibe coded, but be weary of potential security issues.
            """)
st.subheader("4. Robotics Lab web app")
st.markdown("""
    * [Robotics Lab](https://robotics-lab-app.vercel.app/#uno)
    *  Seems to focus more Arduino 
    * Also has lessons, with quizes, also has 3d modeled circuits
    * Caveat to consider: Same as Number 3.
""") 

st.subheader("5. Learn ESP32 web app")
st.markdown("""
    * [Learn ESP32](https://learn-esp32.vercel.app/)
    * Focuses on ESP32 microcontroller, includes lessons and quizes with 3d modeld circuit components.
    * Caveat to consider: Same as Number 3.
""")

st.subheader("6. Fix anything with ifixit.com")
st.markdown("""
    * Looks like a community led effort for the right to repair
    * provides instructions for repair from everything from cars to phones, which is cool.
    * [how to fix phones](https://www.ifixit.com/Device/Phone)
""")

st.subheader("7. BenchTwin")
st.markdown("""
    * [Link here](https://benchtwin.com)
    * 3d electronics simulator that goes off "build before you buy" model
    * not vibe coded from the looks of it
    * shows price of individual parts
    * can search up parts by model  
""")

st.divider()

st.header("Game Design")
st.subheader("1. Text based games in godot")
st.markdown("##### - Youtube tutorial series")
st.markdown("""
 * https://www.youtube.com/playlist?list=PLVos4tTFACXIits0Xr9uxol2nu4t5J0iw 
""")

st.markdown("##### - Someone's blog")
st.markdown("""
 * https://www.hashbangcode.com/article/creating-text-adventure-game-godot 
""")

st.markdown("##### - Forum for ideas")
st.markdown("""
 * https://forum.godotengine.org/t/text-based-adventure-game/20000/3 
""")

st.markdown("##### - Games for ideas")
st.markdown("""
 * https://tinytakinteller.itch.io/the-best-game-ever 
 * https://averyhiebert.itch.io/an-exact-map-of-the-empire 
 * https://reav.itch.io/demon-lord 
""")


st.divider()

st.header("Software Development")

st.subheader("1. Commonmark.org")
st.markdown("""
 * [Check out the website here](https://commonmark.org)
 * teaches markdown
 * could help with documentation
 * gamifies markdown learning
""")
st.subheader("2. Well Structured Queries")
st.markdown("""
    * [Learn SQL here](https://well-structured-queries.vercel.app/app-db/1)
    * looks like you can learn SQL from step 1 here
    * i could probably use this for review.
    * Looks like you have to go in order from the beginning
    * Caveat to consider: This was found on an instagram account that had clear AI slop use. This doesn't mean that the resources put out are 
            all vibe coded, but be weary of potential security issues.
""")

st.subheader("3. Designed To Scale")
st.markdown("""
    * [Learn System Design](https://designed-to-scale.vercel.app/#/)
    * Caveat to consider: This was found on an instagram account that had clear AI slop use. This doesn't mean that the resources put out are 
            all vibe coded, but be weary of potential security issues.      
""")
st.divider()

st.header("American Sign Language")

st.subheader("1. ASL Bloom")
st.markdown("""
    * mobile app
    * free tier
        * only 2 lessons per day
    * beginner friendly
    * deaf asl speakers
    * [seems to include web app](https://www.aslbloom.com/)
    * seems to go more in grammar
""")

st.subheader("2. Lingvano")
st.markdown("""
    * mobile app
    * deaf asl speakers
    * more in depth according to redditors who have tried this one vs asl bloom
    * free tier       
    * [also includes web app](https://www.lingvano.com/asl)
    * curriculum seems to make more sense intuitively compared to ASL bloom
            * starts with conversational words generally
""")

st.subheader("3. Handspeak")
st.markdown("""
    * [website here](https://www.handspeak.com)
    * has lessons and dictionary
    * looks like different levels of sign fluency too
""")

st.subheader("4. Anyysign ")
st.markdown("""
    * also a mobile app
    * seems to emphasize conversation
    * includes dictionary and basic conversations on website
    * [website here](https://anysign.app)
""")

st.subheader("5. deafchildren.org")
st.markdown("""
    * Helps families and their deaf children aclimate to ASL to my understanding
    * has resources to help learn ASL like video stories and classes
    * [check out their resources](https://deafchildren.org/knowledge-center/asl-resources/sign-language-stories/)
""")

st.subheader("6. lifeprint.com")
st.markdown("""
    * [asl numbers poster](https://www.lifeprint.com/asl101/pages-signs/n/numbers.htm#gsc.tab=0)
    * [asl learning resources](https://www.lifeprint.com/asl101/pages-layout/resources.htm#gsc.tab=0)
    * [asl university lessons by levels (to my understanding)](https://www.lifeprint.com/asl101/lessons/lessons.htm#gsc.tab=0)
""")
st.divider()