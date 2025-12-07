import streamlit as st
import numpy as np

st.title("🎮 Rock, Paper, Scissors Game")

# --- Initialize session state ---
if "players" not in st.session_state:
    st.session_state.players = []
if "scoreboard" not in st.session_state:
    st.session_state.scoreboard = {}
if "current_player" not in st.session_state:
    st.session_state.current_player = 0
if "current_round" not in st.session_state:
    st.session_state.current_round = 1
if "game_started" not in st.session_state:
    st.session_state.game_started = False

# --- Inputs before game starts ---
if not st.session_state.game_started:
    numOfPlayers = st.number_input("How many players are going to be playing?", min_value=1, step=1, key="num_players")
    numOfRounds = st.number_input("How many rounds do you want to play? (Minimum is 3)", min_value=3, step=1, key="round_input")

    st.subheader("👥 Enter Player Names")
    players = []
    for i in range(int(numOfPlayers)):
        name = st.text_input(f"Enter name for player {i+1}", key=f"name_{i}")
        if name:
            players.append(name)

    if st.button("Start Game ▶️") and len(players) > 0:
        st.session_state.players = players
        st.session_state.scoreboard = {p: 0 for p in players}
        st.session_state.total_rounds = int(numOfRounds)  # ✅ renamed to avoid conflict
        st.session_state.current_player = 0
        st.session_state.current_round = 1
        st.session_state.game_started = True
        st.rerun()

# --- Game Logic ---
def win(computerChoice, userChoice):
    if (userChoice == "Rock" and computerChoice == "Scissors") or \
       (userChoice == "Scissors" and computerChoice == "Paper") or \
       (userChoice == "Paper" and computerChoice == "Rock"):
        st.success(f"You won! 🎉 Computer chose {computerChoice}")
        return True
    else:
        st.error(f"You lost 😢 Computer chose {computerChoice}")
        return False

# --- Game Loop UI ---
if st.session_state.game_started:
    player = st.session_state.players[st.session_state.current_player]
    round_no = st.session_state.current_round
    total_rounds = st.session_state.total_rounds

    st.markdown(f"### 🎯 {player}'s Turn - Round {round_no}/{total_rounds}")

    userchoice = st.radio(
        f"{player}, choose your move:",
        ["Rock", "Paper", "Scissors"],
        key=f"choice_{player}_{round_no}"
    )
    
    if st.button("Play Round 🪨📄✂️"):
        computerChoice = np.random.choice(["Rock", "Paper", "Scissors"])
        if win(computerChoice, userchoice):
            st.session_state.scoreboard[player] += 1

        # Move to next player or next round
        if st.session_state.current_player + 1 < len(st.session_state.players):
            st.session_state.current_player += 1
        else:
            st.session_state.current_player = 0
            st.session_state.current_round += 1

        # Check if game is over
        if st.session_state.current_round > total_rounds:
            st.session_state.game_started = False

        st.rerun()

# --- Display Scoreboard ---
if st.session_state.scoreboard:
    st.subheader("📊 Scoreboard")
    st.write(st.session_state.scoreboard)

# --- End Game Results ---
if (
    not st.session_state.game_started
    and "total_rounds" in st.session_state
    and st.session_state.current_round > st.session_state.total_rounds
):
    st.subheader("🏁 Final Results")
    st.write(st.session_state.scoreboard)

    max_player = max(st.session_state.scoreboard, key=st.session_state.scoreboard.get)
    min_player = min(st.session_state.scoreboard, key=st.session_state.scoreboard.get)

    st.success(f"🏆 Winner: **{max_player}** with {st.session_state.scoreboard[max_player]} points")
    st.warning(f"🥈 Lowest Score: **{min_player}** with {st.session_state.scoreboard[min_player]} points")

    if st.button("Restart 🔄"):
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        st.rerun()
