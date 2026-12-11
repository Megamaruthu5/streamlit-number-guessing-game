
import streamlit as st
from game import generate_secret_number, check_guess

st.set_page_config(
    page_title="Number Guessing Game",
    page_icon="🎯",
    layout="centered"
)

# Initialize game state
if "secret_number" not in st.session_state:
    st.session_state.secret_number = generate_secret_number()

if "attempts" not in st.session_state:
    st.session_state.attempts = 0

if "game_over" not in st.session_state:
    st.session_state.game_over = False

if "message" not in st.session_state:
    st.session_state.message = "Make your first guess!"

# Application interface
st.title("🎯 Number Guessing Game")

st.write("Guess the secret number between 1 and 100!")

guess = st.number_input(
    "Enter your guess:",
    min_value=1,
    max_value=100,
    step=1
)

if st.button("Submit Guess", disabled=st.session_state.game_over):

    st.session_state.attempts += 1

    result = check_guess(
        guess,
        st.session_state.secret_number
    )

    if result == "low":
        st.session_state.message = "📉 Too low! Try again."

    elif result == "high":
        st.session_state.message = "📈 Too high! Try again."

    else:
        st.session_state.message = (
            f"🎉 Correct! You won in "
            f"{st.session_state.attempts} attempts!"
        )
        st.session_state.game_over = True

st.info(st.session_state.message)

st.write(f"**Attempts:** {st.session_state.attempts}")

if st.session_state.game_over:

    if st.button("🔄 Play Again"):

        st.session_state.secret_number = generate_secret_number()
        st.session_state.attempts = 0
        st.session_state.game_over = False
        st.session_state.message = "New game started!"

        st.rerun()
