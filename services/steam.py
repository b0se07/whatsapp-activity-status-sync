from utils.network import fetch_json

steam_api = "https://api.steampowered.com"

def get_player_summaries(key, steam_id) :

    return fetch_json(f"{steam_api}/ISteamUser/GetPlayerSummaries/v2/?key={key}&steamids={steam_id}")

def get_current_game(summary) :

    player = summary["response"]["players"][0]

    game_name = player.get("gameextrainfo", None)
    game_id = player.get("gameid", None)

    if game_name is None :
        return None

    return {"name" : game_name, "id" : game_id}

def get_game_image_url(game_id) :
    return f"https://cdn.cloudflare.steamstatic.com/steam/apps/{game_id}/header.jpg"