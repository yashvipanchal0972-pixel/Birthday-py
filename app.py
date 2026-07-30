import time
import streamlit as st

# Page settings
st.set_page_config(
    page_title="Happy Birthday Oooooojiiiii!",
    page_icon="🎂",
    layout="centered"
)

# Styling
st.markdown("""
<style>
.stApp {
   background: linear-gradient(-45deg, #141e30, #243b55, #000000, #434343);
    background-size: 400% 400%;
    animation: gradient 12s ease infinite;
}


@keyframes gradient {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

.title {
    text-align: center;
    font-size: 60px;
    font-weight: bold;
    color: white;
    animation: glow 2s infinite alternate;
}

@keyframes glow {
    from { text-shadow: 0 0 10px white; }
    to { text-shadow: 0 0 30px yellow; }
}

.typing {
    font-size: 28px;
    font-weight: bold;
    color: white;
    overflow: hidden;
    white-space: nowrap;
    border-right: 3px solid white;
    animation: typing 5s steps(40, end), blink .8s infinite;
    width: 0;
}

@keyframes typing {
    from { width: 0; }
    to { width: 100%; }
}

@keyframes blink {
    50% { border-color: transparent; }
}

.balloon {
    position: fixed;
    bottom: -120px;
    font-size: 50px;
    z-index: 9999;
    animation: float 12s linear infinite;
}

@keyframes float {
    0% { transform: translateY(0); }
    100% { transform: translateY(-120vh); }
}
</style>

<div class="balloon" style="left:5%; animation-delay:0s;">🎈</div>
<div class="balloon" style="left:20%; animation-delay:2s;">🎈</div>
<div class="balloon" style="left:40%; animation-delay:4s;">🎈</div>
<div class="balloon" style="left:60%; animation-delay:1s;">🎈</div>
<div class="balloon" style="left:80%; animation-delay:3s;">🎈</div>
""", unsafe_allow_html=True)

# Main heading
st.markdown("<div class='title'>🎉 HAPPY BIRTHDAY 🎉</div>", unsafe_allow_html=True)

st.markdown("""
<div class="typing">
May all your dreams come true ❤️
</div>
""", unsafe_allow_html=True)

st.write("")
st.write("To my world happiest born day the person who is make my life greatfull and always support to me in everything. Babe i always love you till the life end my lifeline you are the best person of my life🎂")

# Birthday person's name
name = st.text_input(
    "Enter the birthday oooji's name:",
    placeholder="Type name here..."  
)

if name:
    st.success(f"Mahadev bless you sweetheart I hope you get more sucess in life and get the thing you need and stay with me always  , {name}! 🌟")

# Secret question
st.subheader("🎁 Your Virtual Gift")

wife_answer = st.text_input(
    "💖 What does your wife call you?",
    placeholder="Type: Hubby or your name"
)

# Correct answer can be "hubby" OR the birthday name entered above
accepted_answers = {"hubby","jaan","sweetheart","baby","beblaa"}

if name.strip():
    accepted_answers.add(name.strip().lower())

is_correct = wife_answer.strip().lower() in accepted_answers

if wife_answer:
    if is_correct:
        st.success("Correct answer! Your surprise is unlocked ❤️")
    else:
        st.error("Oops! Wrong answer. Please try again 😊")

# Surprise stays locked until the correct answer is entered
if st.button("🎁 OPEN YOUR SURPRISE 🎁", disabled=not is_correct):
    with st.spinner("Unwrapping your special wish..."):
        time.sleep(1.5)

    st.balloons()
    st.snow()
    st.success("Your surprise is ready! 🎉")

    if name:
        st.info("💡 A Special Message For You:")
        st.write(
            f"Dear {name}, may this year bring you endless joy, "
            "incredible adventures, and massive success in everything you pursue! "
            "Thank you for being awesome. ❤️"
        )

    st.write("🎵 Turn up the volume:")
    st.audio("MaahiVe.mp3", format="audio/mp3")
    st.audio("Taro Pyar Malyo Ne.mp3", format="audio/mp3")

    st.image(
        "https://www.dpsainiflorist.com/wp-content/uploads/2025/04/58065966-D266-4B51-A88A-E85B442A3569-1.jpeg",
        caption="A sweet birthday surprise! 🎂",
        use_container_width=True
    )

# Sidebar
with st.sidebar:
    st.header("🎈 Party Settings")

    party_element = st.selectbox(
        "Choose your favorite party element:",
        ["Confetti Overload", "Sparkling Lights", "Sweet Treats"]
    )

    st.write(f"You selected: **{party_element}**!")
