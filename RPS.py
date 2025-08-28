import random

def player(prev_play, opponent_history=[]):
    if prev_play:
        opponent_history.append(prev_play)

    guess = random.choice(["R", "P", "S"])  # Default random

    if len(opponent_history) > 4:
        pattern_length = 4
        pattern = "".join(opponent_history[-pattern_length:])
        history_str = "".join(opponent_history[:-1])
        idx = history_str.find(pattern)
        if idx != -1 and idx + pattern_length < len(opponent_history):
            predicted_move = opponent_history[idx + pattern_length]
            guess = {"R": "P", "P": "S", "S": "R"}[predicted_move]

    return guess
