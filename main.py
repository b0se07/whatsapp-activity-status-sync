from dotenv import load_dotenv
import os

import services.steam as steam
from utils.network import download_image

load_dotenv()
key = os.getenv("STEAM_API_KEY")
steam_id = os.getenv("STEAM_ID")

game_image_path = "assets/games/temp_game.jpg"

summary = steam.get_player_summaries(key, steam_id)
game = steam.get_current_game(summary)

if game:
    print(f"Playing : {game['name']}")

    image_url = steam.get_game_image_url(game["id"])

    if download_image(image_url, game_image_path) :
        print(f"Downloaded Game Image At : {game_image_path}")
    else :
        print("Download Failed.")

else :
    print("Playing Nothing.")