from dotenv import load_dotenv
import time
import os
import subprocess

import services.steam as steam
from utils.network import download_image
from utils.ipc import send_command

try :
    load_dotenv()
    key = os.getenv("STEAM_API_KEY")
    steam_id = os.getenv("STEAM_ID")

    process = subprocess.Popen(
        ["node", "whatsapp/helper.js"],
        stdin = subprocess.PIPE,
        stdout = subprocess.PIPE,
        text = True
    )

    while True:
        line = process.stdout.readline().strip()

        if line :
            print("Node: ", line)

        if line == "READY" :
            print("\n-- WhatsApp Page Is Loaded !\n")
            break

        if line == "READY_TIMEOUT" :
            print("\n-- [READY_TIMEOUT] WhatsApp Page Should Be Loaded !\n")
            break


    game_image_path = "assets/games/temp_game.jpg"
    default_image_path = "assets/default/default01_pfp.jpeg"

    summary = steam.get_player_summaries(key, steam_id)
    game = steam.get_current_game(summary)

    if game:
        game_name = game['name']
        image_url = steam.get_game_image_url(game["id"])

        if download_image(image_url, game_image_path) :
            print(f"Downloaded ArtWork At : {game_image_path}")
        else :
            print("ArtWork Download Failed.")


        command = {"action" : "set_pfp",
                        "path" : game_image_path}

        send_command(process, command)
        
        response = process.stdout.readline().strip()
        print(response)

    else :
        command = {"action" : "set_pfp", 
                   "path" : default_image_path}

        send_command(process, command)
            
        response = process.stdout.readline().strip()
        print(response)

finally :
    if process.poll() is None :
        subprocess.run(
            ["taskkill", "/F", "/T", "/PID", str(process.pid)],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )

