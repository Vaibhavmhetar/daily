import streamlit as st
import random

# Initialize affirmations
if "affirmations" not in st.session_state:
    st.session_state.affirmations = [
        "I am capable of achieving great things.",
        "I radiate positivity and confidence.",
        "Every day is a fresh start.",
        "I believe in myself and my abilities.",
        "Challenges help me grow stronger."
    ]

# Page setup
st.set_page_config(page_title="Daily Affirmation Generator", layout="centered")
st.title("🌞 Daily Affirmation Generator")

# Sidebar actions
action = st.sidebar.radio("Choose Action", ["Get Affirmation", "Add Affirmation"])

# Get Random Affirmation
if action == "Get Affirmation":
    if st.button("Show Me an Affirmation"):
        affirmation = random.choice(st.session_state.affirmations)
        st.success(affirmation)

# Add a New Affirmation
elif action == "Add Affirmation":
    new_affirmation = st.text_input("Write your affirmation")
    if st.button("Add Affirmation"):
        if new_affirmation.strip() == "":
            st.error("Affirmation cannot be empty.")
        else:
            st.session_state.affirmations.append(new_affirmation.strip())
            st.success("Affirmation added! 🌟")

# Optional: Display all affirmations
with st.expander("📜 View All Affirmations"):
    for i, aff in enumerate(st.session_state.affirmations, 1):
        st.write(f"{i}. {aff}")
