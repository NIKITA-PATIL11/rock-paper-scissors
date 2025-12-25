import random

def player(prev_play, opponent_history=[]):
    if prev_play != "":
        opponent_history.append(prev_play)

    if len(opponent_history) == 0:
        return "R"

    def counter(move):
        return {"R": "P", "P": "S", "S": "R"}[move]

    if len(opponent_history) >= 3:
        if opponent_history[-1] == opponent_history[-2] == opponent_history[-3]:
            return counter(opponent_history[-1])

    if len(opponent_history) >= 4:
        pattern = opponent_history[-3:]
        cycles = [["R", "P", "S"], ["P", "S", "R"], ["S", "R", "P"]]
        for cycle in cycles:
            if pattern == cycle:
                return counter(cycle[0])

    freq = {"R": 0, "P": 0, "S": 0}
    for move in opponent_history:
        freq[move] += 1

    return counter(max(freq, key=freq.get))
