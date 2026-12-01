states = ["standing", "jumping", "ducking", "diving"]
actions = ["press-b", "press-down", "release-down"]

# (from_state, action) -> to_state
transitions = {
    ("standing", "press-b"): "jumping",
    ("standing", "press-down"): "ducking",
    ("jumping", "press-down"): "diving",
    ("ducking", "release-down"): "standing",
}

def handle_input(state, input_action):
    return transitions.get((state, input_action), state)  # unchanged if no edge
