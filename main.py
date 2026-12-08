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
default_game_image_path = "assets/default/steam_default.jpg"
default_image_path = "assets/default/default02_pfp.jpeg"

try :
    load_dotenv()
    key = os.getenv("STEAM_API_KEY")
    steam_id = os.getenv("STEAM_ID")

    # Default Sleep Time
    sleepTime = 90

    # Universal Loop -- Repeat every {sleepTime}secs
    while True :

        summary = steam.get_player_summaries(key, steam_id)
        game = steam.get_current_game(summary)

        state = client_state.load_state()

        # TODO : if steam offline loop after 60secs, if not 30secs  
        if game:
            sleepTime = 120

            print(f"\n-- Playing : {game['name']}")

            # If PFP Already Set To Game
            if (state["pfp"] == "game" or state["about"] == "game") and state["game_id"] == game["id"] :
                print(f"-- PFP Already Set To : {game['name']}")

            # Else Update WhatsApp
            else :
                # # Download Image
                # image_url = steam.get_game_image_url(game["id"])

                # if download_image(image_url, game_image_path) :
                #     print(f"-- Downloaded Game ArtWork At : {game_image_path}")
                #     pfp_to_set = pfp_make.pfp_blurred_text(game_image_path, )
                # else :
                #     print("-- [FAILED] Game ArtWork Download Failed !")
                
                # Create Text For Setting About
                aboutText = "🎮 | Currently Playing : " + game['name']

                try : 
                    # Start Node Server
                    print("\n-- Starting Whatsapp Subprocess")
                    process = start_whatsapp()
                    wait_for_whatsapp(process)

                    # Send About Command
                    command = {
                        "action" : "set_about", 
                        "text" : aboutText,
                        "time" : 28800
                        }
                    send_command(process, command)

                    # Recieve Response
                    response = process.stdout.readline().strip()
                    print(response)

                    # For About    
                    if response == "ABOUT_UPDATED: SUCCESS":
                        # Update client_state.json
                        state["about"] = "game"
                        state["game_id"] = game["id"]
                        client_state.save_state(state)

                        print(f"-- [SUCCESS] Updated About To : {aboutText}")

                    # For PFP
                    if response == "PFP_UPDATED: true":
                        # Update client_state.json
                        state["pfp"] = "game"
                        state["game_id"] = game["id"]
                        client_state.save_state(state)

                        print(f"-- [SUCCESS] Updated PFP To : {game_image_path}")

                finally :
                    stop_whatsapp(process)
                    print("-- Closed Whatsapp")

        else :
            sleepTime = 60

            print("\n-- Playing Nothing ")

            if state["pfp"] == "default" and state["about"] == "default" :
                print("-- Client State Already Set To Default")

            else :

                # Create Text For Setting About
                aboutText = "🟥 | Doing Nothing"

                try : 
                    # Start Node Server
                    print("\n-- Starting Whatsapp Subprocess")
                    process = start_whatsapp()
                    wait_for_whatsapp(process)

                    # Send Command
                    command = {
                        "action" : "set_about", 
                        "text" : aboutText,
                        "time" : 60
                        }
                    send_command(process, command)

                    # Recieve Response
                    response = process.stdout.readline().strip()

                    # For About    
                    if response == "ABOUT_UPDATED: SUCCESS":
                        # Update client_state.json
                        state["about"] = "default"
                        state["game_id"] = None
                        client_state.save_state(state)

                        print(f"-- [SUCCESS] Updated About To : {aboutText} For 60secs")

                    # For PFP
                    if response == "PFP_UPDATED: SUCCESS":
                        # Update client_state.json
                        state["pfp"] = "default"
                        state["game_id"] = None
                        client_state.save_state(state)

                        print(f"-- [SUCCESS] Updated PFP To : {default_image_path}")
                                   
                finally :
                    stop_whatsapp(process)
                    print("-- Closed Whatsapp")

        # Wait
        print(f"Sleeping For : {sleepTime}") 
        time.sleep(sleepTime)

finally :
    stop_whatsapp(process)

