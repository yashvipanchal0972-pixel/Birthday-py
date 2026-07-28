
import streamlit as st
import streamlit.components.v1 as components
import time

st.set_page_config(
    page_title="Happy Birthday",
    page_icon="🎂",
    layout="centered"
)

st.markdown("""
<style>

.stApp{
background:linear-gradient(-45deg,#ff416c,#ff4b2b,#ff9a9e,#fad0c4);
background-size:400% 400%;
animation:gradient 12s ease infinite;
}

@keyframes gradient{
0%{background-position:0% 50%;}
50%{background-position:100% 50%;}
100%{background-position:0% 50%;}
}

.title{
text-align:center;
font-size:60px;
font-weight:bold;
color:white;
animation:glow 2s infinite alternate;
}

@keyframes glow{
from{text-shadow:0 0 10px white;}
to{text-shadow:0 0 30px yellow;}
}

.card{
background:rgba(255,255,255,.2);
backdrop-filter:blur(12px);
padding:25px;
border-radius:20px;
color:white;
box-shadow:0 0 20px rgba(0,0,0,.3);
}

.typing{
font-size:28px;
font-weight:bold;
overflow:hidden;
white-space:nowrap;
border-right:3px solid white;
animation:typing 5s steps(40,end), blink .8s infinite;
width:0;
}

@keyframes typing{
from{width:0}
to{width:100%}
}

@keyframes blink{
50%{border-color:transparent;}
}

</style>
""",unsafe_allow_html=True)

st.markdown("<div class='title'>🎉 HAPPY BIRTHDAY 🎉</div>",unsafe_allow_html=True)
components.html("""

<style>

.balloon{
position:fixed;
bottom:-120px;
font-size:50px;
animation:float 12s linear infinite;
}

@keyframes float{

0%{
transform:translateY(0);
}

100%{
transform:translateY(-120vh);
}

}

</style>

<div class="balloon" style="left:5%;animation-delay:0s;">🎈</div>
<div class="balloon" style="left:20%;animation-delay:2s;">🎈</div>
<div class="balloon" style="left:40%;animation-delay:4s;">🎈</div>
<div class="balloon" style="left:60%;animation-delay:1s;">🎈</div>
<div class="balloon" style="left:80%;animation-delay:3s;">🎈</div>

""",height=0)
st.markdown("""
<div class="typing">
May all your dreams come true ❤️
</div>
""",unsafe_allow_html=True)
if st.button("🎁 OPEN YOUR SURPRISE 🎁"):

    st.balloons()

    st.snow()

    st.success("Your surprise is ready!")

    st.audio("MaahiVe.mp3")
    st.audio("Taro Pyar Malyo Ne.mp3") \

    st.image("https://www.dpsainiflorist.com/wp-content/uploads/2025/04/58065966-D266-4B51-A88A-E85B442A3569-1.jpeg",
             use_container_width=True)

                                                                2