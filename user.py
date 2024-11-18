import streamlit as st
import random

# Function to start the guessing game
def start_game():
    st.title('Number Guessing Game')

    # Generate a random number between 1 and 100
    secret_number = random.randint(1, 100)

    # Session state to keep track of attempts and whether the game is ongoing
    if 'attempts' not in st.session_state:
        st.session_state.attempts = 0
        st.session_state.game_over = False

    # Game logic
    if st.session_state.game_over:
        st.write(f"Congratulations! You guessed the number in {st.session_state.attempts} attempts.")
        st.button("Restart Game", on_click=reset_game)
        return

    # User input for guessing
    guess = st.number_input('Guess a number between 1 and 100:', min_value=1, max_value=100, step=1)

    # When the user presses the "Guess" button
    if st.button('Submit Guess'):
        st.session_state.attempts += 1

        # Check if the guess is correct
        if guess < secret_number:
            st.write("Too low! Try again.")
        elif guess > secret_number:
            st.write("Too high! Try again.")
        else:
            st.session_state.game_over = True
            st.write(f"Correct! The secret number was {secret_number}.")

# Function to reset the game
def reset_game():
    st.session_state.attempts = 0
    st.session_state.game_over = False
    start_game()

# Run the game
start_game()






