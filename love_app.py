import streamlit as st
from datetime import date
import random
import time

# 💞 Customize
start_date = date(2023, 2, 19)
today = date.today()
days_together = (today - start_date).days

# 🌸 Set page title and online icon (must be public URL from GitHub)
st.set_page_config(
    page_title="Siyam ❤️ Mabiya",
    page_icon="https://raw.githubusercontent.com/YourUsername/love_app/main/icon.png",
    layout="centered",
)

# 🎨 Full-page pink background & button style
st.markdown(
    """
    <style>
    html, body, [class*="stApp"], .main {
        background-color: #ffe6f0 !important;
    }
    .stButton>button {
        background-color: #ffb6c1;
        color: black;
        font-size: 18px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# 💌 Title and days together
st.markdown("<h1 style='text-align: center; color: #ff3366;'>Siyam ❤️ Mabiya</h1>", unsafe_allow_html=True)
st.markdown(f"<h3 style='text-align: center; color: #ff6699;'>{days_together} days of love 💕</h3>", unsafe_allow_html=True)

# 🩷 Button to trigger balloons
yay_btn = st.button("Yayyy 🥰")
if yay_btn:
    st.balloons()

# 🌸 Animated hearts
heart_placeholder = st.empty()
heart_emojis = ["💖", "💘", "💕"]

# Initialize hearts with random positions and sizes
hearts = []
for _ in range(15):
    heart = {
        "x": random.randint(0, 90),
        "y": random.randint(30, 80),
        "size": random.randint(20, 35),
        "emoji": random.choice(heart_emojis)
    }
    hearts.append(heart)

# Animate hearts
while True:
    hearts_html = ""
    for heart in hearts:
        hearts_html += f"<div style='position:absolute; left:{heart['x']}%; top:{heart['y']}%; font-size:{heart['size']}px;'>{heart['emoji']}</div>"
        # Move heart upwards
        heart['y'] -= 1
        # Reset if it goes off the top
        if heart['y'] < -10:
            heart['y'] = 100
            heart['x'] = random.randint(0, 90)
            heart['size'] = random.randint(20, 35)
            heart['emoji'] = random.choice(heart_emojis)

    heart_placeholder.markdown(f"<div style='position: relative; height: 400px;'>{hearts_html}</div>", unsafe_allow_html=True)
    time.sleep(0.05)
