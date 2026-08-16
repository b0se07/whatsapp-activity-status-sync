import json

STATE_FILE = "client_state.json"

def load_state() :
    with open(STATE_FILE, "r") as file :
        return json.load(file)

def save_state(state) :
    with open (STATE_FILE, "w") as file :
        json.dump(state, file, indent=4)