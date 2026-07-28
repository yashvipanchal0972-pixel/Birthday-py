import streamlit as st
import time

# 1. Page Configuration (Sets the browser tab title and icon)
st.set_page_config( page_title="Happy Birthday!", page_icon="🎂",layout="centered")

# 2. Main Title and Greeting Banner
st.title("🎉 Happy Birthday! 🎉")
st.write("Welcome to this special digital celebration created entirely in Python.")

# 3. Interactive Input Field
name = st.text_input("Enter the birthday star's name:", placeholder="Type name here...")

if name:
    # 4. Success Banner and Celebratory Trigger
    st.success(f"🌟 Wishing you the happiest of days, {name}! 🌟")
    st.balloons()  # Floats virtual balloons across the screen

    # 5. Interactive Surprise Reveal Button
    st.subheader("🎁 Your Virtual Gift")
    if st.button("Click to open your present!"):
        with st.spinner("Unwrapping your special wish..."):
            time.sleep(1.5)  # Creates a brief dramatic pause


        st.image("https://unsplash.com",caption="Here is a virtual cake for a sweet year ahead!",use_container_width=True)

        st.info("💡 **A Special Message For You:**")
        st.write(
            f"Dear {name}, may this year bring you endless joy, "
            f"incredible adventures, and massive success in everything you pursue! "
            f"Thank you for being awesome."
        )

        # Audio Player (Optional: replace with your own audio file link)
        st.write("🎵 **Turn up the volume:**")
        st.audio("MaahiVe.mp3", format="audio/mp3")
        st.audio("Taro Pyar Malyo Ne.mp3", format="audio/mp3")

with st.sidebar:
    st.header("🎈 Party Settings")
    confetti_color = st.selectbox("Choose your favorite party element:",["Confetti Overload", "Sparkling Lights", "Sweet Treats"])
    st.write(f"You selected {confetti_color}! Enjoy the celebration.")

st.image("https://unsplash.com/photos/a-birthday-cake-with-lit-candles-sitting-on-a-table-GZ44SmEfMps")

















