# -------------------------------------------------
# Name: Yonatan Brunshtein
# Course: ICS3U
# Teacher: Mr. Naccarato
# Program: Market Cap Battle Game
#
# Description:
# Streamlit game where you guess which company has a higher market cap.
# Correct streak increases automatically, wrong guesses reset streak.
# High score is saved for the session.
# Background music plays with mute/unmute toggle.
# -------------------------------------------------

import streamlit as st
import random

# -------------------------------
# Page setup
# -------------------------------
st.set_page_config(
    page_title="Market Cap Battle",
    page_icon="📊",
    layout="centered"
)

# -------------------------------
# Company data (market cap in billions USD)
# -------------------------------
companies = [
    {"name": "Apple", "cap": 3000, "logo": "https://upload.wikimedia.org/wikipedia/commons/f/fa/Apple_logo_black.svg"},
    {"name": "Microsoft", "cap": 2800, "logo": "https://upload.wikimedia.org/wikipedia/commons/4/44/Microsoft_logo.svg"},
    {"name": "Google", "cap": 1900, "logo": "https://upload.wikimedia.org/wikipedia/commons/2/2f/Google_2015_logo.svg"},
    {"name": "Amazon", "cap": 1600, "logo": "https://upload.wikimedia.org/wikipedia/commons/a/a9/Amazon_logo.svg"},
    {"name": "NVIDIA", "cap": 2200, "logo": "https://upload.wikimedia.org/wikipedia/commons/2/21/Nvidia_logo.svg"},
    {"name": "Meta", "cap": 1200, "logo": "https://upload.wikimedia.org/wikipedia/commons/0/05/Meta_Platforms_Inc._logo.svg"},
    {"name": "Tesla", "cap": 800, "logo": "https://upload.wikimedia.org/wikipedia/commons/b/bd/Tesla_Motors.svg"},
    {"name": "Netflix", "cap": 250, "logo": "https://upload.wikimedia.org/wikipedia/commons/0/08/Netflix_2015_logo.svg"},
    {"name": "Coca-Cola", "cap": 260, "logo": "https://upload.wikimedia.org/wikipedia/commons/c/ce/Coca-Cola_logo.svg"},
    {"name": "Nike", "cap": 180, "logo": "https://upload.wikimedia.org/wikipedia/commons/a/a6/Logo_NIKE.svg"},
    {"name": "Disney", "cap": 350, "logo": "https://upload.wikimedia.org/wikipedia/commons/3/3e/Disney_wordmark.svg"},
    {"name": "Intel", "cap": 220, "logo": "https://upload.wikimedia.org/wikipedia/commons/c/c9/Intel-logo.svg"},
    {"name": "Samsung", "cap": 500, "logo": "https://upload.wikimedia.org/wikipedia/commons/2/24/Samsung_Logo.svg"},
    {"name": "Toyota", "cap": 300, "logo": "https://upload.wikimedia.org/wikipedia/commons/9/9d/Toyota_logo.svg"},
    {"name": "PayPal", "cap": 200, "logo": "https://upload.wikimedia.org/wikipedia/commons/b/b5/PayPal.svg"},
    {"name": "Adobe", "cap": 280, "logo": "https://upload.wikimedia.org/wikipedia/commons/2/20/Adobe_Corporate_Logo.png"},
    {"name": "McDonald's", "cap": 190, "logo": "https://upload.wikimedia.org/wikipedia/commons/4/4e/McDonald%27s_Golden_Arches.svg"}
]

# -------------------------------
# Session state for streak, pair, mute, feedback, high score
# -------------------------------
if "score" not in st.session_state:
    st.session_state.score = 0

if "high_score" not in st.session_state:
    st.session_state.high_score = 0

if "pair" not in st.session_state:
    st.session_state.pair = random.sample(companies, 2)

if "mute" not in st.session_state:
    st.session_state.mute = False

if "feedback" not in st.session_state:
    st.session_state.feedback = ""

# -------------------------------
# Helper functions
# -------------------------------
def new_round():
    st.session_state.pair = random.sample(companies, 2)
    st.session_state.feedback = ""

def reset_game():
    if st.session_state.score > st.session_state.high_score:
        st.session_state.high_score = st.session_state.score
    st.session_state.score = 0
    new_round()

def check_answer(selected_name):
    c1, c2 = st.session_state.pair
    winner = c1 if c1["cap"] > c2["cap"] else c2

    if selected_name == winner["name"]:
        st.session_state.score += 1
        if st.session_state.score > st.session_state.high_score:
            st.session_state.high_score = st.session_state.score
        st.session_state.feedback = "✅ Correct! Keep going..."
        new_round()
    else:
        st.session_state.feedback = f"❌ Incorrect! {winner['name']} was higher. Streak reset."
        reset_game()

# -------------------------------
# UI
# -------------------------------
st.title("📊 Market Cap Battle")
st.subheader("Which company is worth more?")

st.markdown("Build a streak by choosing the company with the higher market cap.")

# Background music (optional)
# You can replace this URL with any online mp3 you like
if not st.session_state.mute:
    st.audio("https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3", format="audio/mp3", start_time=0)

# Mute toggle
if st.button("🔇 Mute" if not st.session_state.mute else "🔊 Unmute"):
    st.session_state.mute = not st.session_state.mute

st.markdown(f"## 🔥 Current Streak: **{st.session_state.score}**")
st.markdown(f"## 🏆 High Score: **{st.session_state.high_score}**")

company1, company2 = st.session_state.pair
col1, col2 = st.columns(2)

with col1:
    st.image(company1["logo"], width=140)
    st.subheader(company1["name"])
    if st.button(f"Choose {company1['name']}"):
        check_answer(company1["name"])

with col2:
    st.image(company2["logo"], width=140)
    st.subheader(company2["name"])
    if st.button(f"Choose {company2['name']}"):
        check_answer(company2["name"])

# Feedback
if st.session_state.feedback:
    st.markdown(f"### {st.session_state.feedback}")

st.markdown("---")
st.caption("Correct answers continue automatically. One mistake resets the streak.")
