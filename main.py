from dotenv import load_dotenv
import time
import os

from utils.whatsapp_subprocess import start_whatsapp, stop_whatsapp, wait_for_whatsapp
import services.steam as steam
from utils.network import download_image
from utils.ipc import send_command
import utils.client_state as client_state

# Images
game_image_path = "assets/games/temp_game.jpg"
default_image_path = "assets/default/default02_pfp.jpeg"

try :
    load_dotenv()
    key = os.getenv("STEAM_API_KEY")
    steam_id = os.getenv("STEAM_ID")

    # process = start_whatsapp()

    # Universal Loop -- Repeat every 60secs
    while True :

        summary = steam.get_player_summaries(key, steam_id)
        game = steam.get_current_game(summary)

        state = client_state.load_state()

        if game:
            print(f"\n-- Playing : {game['name']}")

            # If PFP Already Set To Game
            if state["pfp"] == "game" and state["game_id"] == game["id"] :
                print(f"-- PFP Already Set To : {game['name']}")

            # Else Download And Update PFP
            else :
                # Download
                image_url = steam.get_game_image_url(game["id"])

                if download_image(image_url, game_image_path) :
                    print(f"-- Downloaded Game ArtWork At : {game_image_path}")
                else :
                    print("-- [FAILED] Game ArtWork Download Failed !")

                try : 
                    # Start Node Server
                    print("\n-- Starting Whatsapp Subprocess")
                    process = start_whatsapp()
                    wait_for_whatsapp(process)

                    # Send Command
                    command = {
                        "action" : "set_pfp", 
                        "path" : game_image_path
                        }
                    
                    send_command(process, command)

                    # Recieve Response
                    response = process.stdout.readline().strip()
                    print(response)

                    if response == "PFP_UPDATED : true":
                        # Update client_state.json
                        state["pfp"] = "game"
                        state["game_id"] = game["id"]
                        client_state.save_state(state)

                        print(f"-- [SUCCESS] Updated PFP To : {game_image_path}")


                finally :
                    stop_whatsapp(process)
                    print("-- Closed Whatsapp")

        else :
            print("\n-- Playing Nothing ")

            if state["pfp"] == "default" :
                print("-- PFP Already Set To Default")

            else :
                try : 
                    # Start Node Server
                    print("\n-- Starting Whatsapp Subprocess")
                    process = start_whatsapp()
                    wait_for_whatsapp(process)

                    # Send Command
                    command = {
                        "action" : "set_pfp", 
                        "path" : default_image_path
                        }
                    
                    send_command(process, command)

                    # Recieve Response
                    response = process.stdout.readline().strip()

                    if response == "PFP_UPDATED : true":
                        # Update client_state.json
                        state["pfp"] = "default"
                        state["game_id"] = None
                        client_state.save_state(state)

                        print(f"-- [SUCCESS] Updated PFP To : {default_image_path}")

                finally :
                    stop_whatsapp(process)
                    print("-- Closed Whatsapp")

        # Wait 
        time.sleep(30)

finally :
    stop_whatsapp(process)

