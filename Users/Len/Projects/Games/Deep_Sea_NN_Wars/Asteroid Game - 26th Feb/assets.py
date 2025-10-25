import os
import pygame
import json
from constants import *

def load_sound(file_path, volume):
    try:
        sound = pygame.mixer.Sound(file_path)
        sound.set_volume(volume)
        return sound
    except pygame.error as e:
        print(f"Error loading {file_path}: {e}")
        return None

def load_assets():
    sound_categories = {}
    sound_root = "Sound"
    for root, dirs, files in os.walk(sound_root):
        category = os.path.relpath(root, sound_root).replace(os.sep, "/").lower()
        if category == ".":
            category = "general"
        wav_files = [f for f in files if f.endswith('.wav')]
        if wav_files:
            sound_categories[category] = [(load_sound(os.path.join(root, f), 0.5), os.path.join(root, f)) for f in wav_files if load_sound(os.path.join(root, f), 0.5)]

    shoot_sound = next((s for cat, sounds in sound_categories.items() if "general" in cat for s, path in sounds if "shoot" in os.path.basename(path).lower()), None)
    fail_sound = next((s for cat, sounds in sound_categories.items() if "general" in cat for s, path in sounds if "fail" in os.path.basename(path).lower()), None)
    break_small = next((s for cat, sounds in sound_categories.items() if "general" in cat for s, path in sounds if "break_small" in os.path.basename(path).lower()), None)
    break_medium = next((s for cat, sounds in sound_categories.items() if "general" in cat for s, path in sounds if "break_medium" in os.path.basename(path).lower()), None)
    break_large = next((s for cat, sounds in sound_categories.items() if "general" in cat for s, path in sounds if "break_large" in os.path.basename(path).lower()), None)
    ufo_hit_sound = next((s for cat, sounds in sound_categories.items() if "general" in cat for s, path in sounds if "ufo_hit" in os.path.basename(path).lower()), None)
    ufo_spawn_sound = next((s for cat, sounds in sound_categories.items() if "general" in cat for s, path in sounds if "ufo_spawn" in os.path.basename(path).lower()), None)
    credits_sound = next((s for cat, sounds in sound_categories.items() if "general" in cat for s, path in sounds if "title" in os.path.basename(path).lower()), None)

    welcome_sounds = [s for s, _ in sound_categories.get("general/startup/welcome", [])]
    name_sounds = [s for s, _ in sound_categories.get("general/startup/name", [])]
    launch_sounds = [s for s, _ in sound_categories.get("general/startup/launch", [])]

    ufo_sound_map = {}
    ufo_types = ["climatecrisis", "cnn", "jesus", "orangemanbad", "pharma", "usaid", "dei", "isis"]
    for ufo_type in ufo_types:
        ufo_sound_map[ufo_type] = {"spawn": [], "shot": []}
        for cat, sounds in sound_categories.items():
            if f"ufos/types/{ufo_type}/spawn" in cat.lower():
                ufo_sound_map[ufo_type]["spawn"].extend([s for s, _ in sounds])
            elif f"ufos/types/{ufo_type}/shot" in cat.lower():
                ufo_sound_map[ufo_type]["shot"].extend([s for s, _ in sounds])
        print(f"Mapped {len(ufo_sound_map[ufo_type]['spawn'])} spawn and {len(ufo_sound_map[ufo_type]['shot'])} shot sounds for UFO type: {ufo_type}")

    collision_sounds = [s for s, _ in sound_categories.get("ufos/collision", [])]
    reward_sounds = [s for s, _ in sound_categories.get("ufos/rewards", [])]
    safespace_spawn_sounds = [s for s, _ in sound_categories.get("safespace/spawn", [])]
    safespace_hover_sounds = [s for s, _ in sound_categories.get("safespace/hover", [])]
    stop_playing_sounds = [s for s, _ in sound_categories.get("special/stopplaying", [])]
    self_cancel_sounds = [s for s, _ in sound_categories.get("special/selfcancel", [])]

    game_over_songs = [os.path.join("Sound/Songs", f) for f in os.listdir("Sound/Songs") if f.endswith('.mp3') and "background_music" not in f.lower()]
    background_music_file = "Sound/Songs/background_music.wav"

    meme_folder = "Artwork/Memes"
    meme_files = [filename for root, _, filenames in os.walk(meme_folder) for filename in filenames if filename.lower().endswith('.jpg')]
    meme_images = {}
    for meme_file in meme_files:
        file_path = os.path.join(meme_folder, meme_file)
        try:
            img = pygame.image.load(file_path).convert_alpha()
            img = pygame.transform.scale(img, (200, 200))
            meme_images[meme_file] = img
        except pygame.error as e:
            print(f"Error loading {file_path}: {e}")
            meme_images[meme_file] = pygame.Surface((200, 200))
            meme_images[meme_file].fill(WHITE)

    return {
        "shoot_sound": shoot_sound, "fail_sound": fail_sound, "break_small": break_small,
        "break_medium": break_medium, "break_large": break_large, "ufo_hit_sound": ufo_hit_sound,
        "ufo_spawn_sound": ufo_spawn_sound, "credits_sound": credits_sound, "welcome_sounds": welcome_sounds,
        "name_sounds": name_sounds, "launch_sounds": launch_sounds, "ufo_sound_map": ufo_sound_map,
        "collision_sounds": collision_sounds, "reward_sounds": reward_sounds, "safespace_spawn_sounds": safespace_spawn_sounds,
        "safespace_hover_sounds": safespace_hover_sounds, "stop_playing_sounds": stop_playing_sounds,
        "self_cancel_sounds": self_cancel_sounds, "game_over_songs": game_over_songs,
        "background_music_file": background_music_file, "meme_images": meme_images
    }

def load_music(file_path, volume, fade_ms=0):
    try:
        pygame.mixer.music.load(file_path)
        pygame.mixer.music.set_volume(volume)
        pygame.mixer.music.play(-1, fade_ms=fade_ms)
    except pygame.error as e:
        print(f"Error loading {file_path}: {e}")
    return int(pygame.mixer.Sound(file_path).get_length() * 60)

def load_high_scores():
    try:
        with open(HIGH_SCORE_FILE, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

def save_high_scores(scores):
    with open(HIGH_SCORE_FILE, "w") as f:
        json.dump(scores, f)

GAME_STATE_FILE = "game_state.json"
def save_game_state(game):
    state = {
        "player_name": game.player_name,
        "score": game.score,
        "lives": game.lives,
        "usaid_funding": game.usaid_funding,
        "cnn_funding": game.cnn_funding,
        "national_debt": game.national_debt,
        "ufo_kills": game.ufo_kills,
        "asteroid_kills": game.asteroid_kills
    }
    with open(GAME_STATE_FILE, "w") as f:
        json.dump(state, f)

def load_game_state(player_name):
    try:
        with open(GAME_STATE_FILE, "r") as f:
            state = json.load(f)
            if state["player_name"] == player_name:
                return state
    except (FileNotFoundError, json.JSONDecodeError):
        return None
    return None