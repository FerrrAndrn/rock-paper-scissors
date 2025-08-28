import random

def play(player1, player2, num_games, verbose=False):
    p1_wins = 0
    p2_wins = 0
    ties = 0
    prev_play1 = ""
    prev_play2 = ""
    for game in range(num_games):
        move1 = player1(prev_play2)
        move2 = player2(prev_play1)
        if move1 not in ["R", "P", "S"]:
            move1 = "R"
        if move2 not in ["R", "P", "S"]:
            move2 = "R"
        if verbose:
            print(f"Game {game + 1}: Player1 {move1} vs Player2 {move2}")
        if move1 == move2:
            ties += 1
        elif (move1 == "R" and move2 == "S") or (move1 == "P" and move2 == "R") or (move1 == "S" and move2 == "P"):
            p1_wins += 1
        else:
            p2_wins += 1
        prev_play1 = move1
        prev_play2 = move2
    print(f"Results after {num_games} games:")
    print(f"Player1 wins: {p1_wins}, Player2 wins: {p2_wins}, Ties: {ties}")
    print(f"Win Rate Player1: {p1_wins / num_games * 100:.2f}%\n")

# Bots lawan
def quincy(prev_play, opponent_history=[]):
    choices = ["R", "P", "S", "R", "P"]
    return choices[len(opponent_history) % len(choices)]

def kris(prev_play, opponent_history=[]):
    if not prev_play:
        return "R"
    last_three = opponent_history[-3:]
    if last_three.count("R") > last_three.count("P") and last_three.count("R") > last_three.count("S"):
        return "P"
    if last_three.count("P") > last_three.count("R") and last_three.count("P") > last_three.count("S"):
        return "S"
    return "R"

def abbey(prev_play, opponent_history=[]):
    if not prev_play:
        return "S"
    if prev_play == "R":
        return "P"
    if prev_play == "P":
        return "S"
    return "R"

def mrugesh(prev_play, opponent_history=[]):
    if len(opponent_history) < 4:
        return "R"
    last_four = opponent_history[-4:]
    prediction = max(set(last_four), key=last_four.count)
    return {"R": "P", "P": "S", "S": "R"}[prediction]
