import pygame
from constants import *
from game_state import GameState
from game_logic import update_game_state
from rendering import draw_screen
from assets import load_assets, save_game_state, load_game_state

pygame.init()
pygame.mixer.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Deep CNN Wars")

RADIO_STREAMS = {
    "1": ("Europop", "http://stream.zeno.fm/6v8n5k7v8k8uv"),
    "2": ("Rock", "http://icecast.vrtcdn.be/radio2_rock_high.mp3"),
    "3": ("Smooth Jazz", "http://stream.smoothjazz.com/smoothjazz.mp3"),
    "4": ("Metal", "http://stream.radiorecord.ru/metal/metal.mp3"),
    "5": ("Czech", "http://icecast8.play.cz/cro2-256.mp3"),
    "6": ("Slovak", "http://icecast.stv.livebox.sk/slovensko_128.mp3")
}

def main():
    assets = load_assets()
    pygame.mixer.music.stop()
    last_player_name = ""
    current_genre = None

    while True:
        saved_state = load_game_state(last_player_name) if last_player_name else None
        game = GameState(player_name=last_player_name)
        if saved_state:
            game.score = saved_state["score"]
            game.lives = saved_state["lives"]
            game.usaid_funding = saved_state["usaid_funding"]
            game.cnn_funding = saved_state["cnn_funding"]
            game.national_debt = saved_state["national_debt"]
            game.ufo_kills = saved_state["ufo_kills"]
            game.asteroid_kills = saved_state["asteroid_kills"]
            print(f"Loaded game state for {last_player_name}")

        if assets["credits_sound"]:
            pygame.mixer.music.load("Sound/General/title.wav")
            pygame.mixer.music.set_volume(0.1)
            pygame.mixer.music.play(-1)

        clock = pygame.time.Clock()
        running = True
        frame_count = 0
        name = last_player_name
        fade_out_timer = 0

        while running:
            input_detected = False
            name_input = False
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    input_detected = True
                    if event.key == pygame.K_q:
                        running = False
                        pygame.quit()
                        return
                    elif not game.game_started:
                        if event.key == pygame.K_RETURN and name:
                            game.player_name = name
                            last_player_name = name
                            game.fade_out_timer = TITLE_FADE_OUT
                            game.launch_transition = False
                            pygame.mixer.music.fadeout(500)
                        elif event.key == pygame.K_BACKSPACE:
                            name = name[:-1]
                            game.player_name = name
                            name_input = True
                        elif event.key == pygame.K_SPACE:
                            name += " "
                            game.player_name = name
                            name_input = True
                        elif event.unicode:
                            name += event.unicode
                            game.player_name = name
                            name_input = True
                    elif game.game_over:
                        if game.game_over_display_timer <= 0:
                            if event.key == pygame.K_n:
                                fade_out_timer = 180
                                pygame.mixer.music.fadeout(3000)
                                last_player_name = ""
                            elif event.key == pygame.K_c:
                                fade_out_timer = 180
                                pygame.mixer.music.fadeout(3000)
                                if assets["credits_sound"]:
                                    pygame.mixer.music.load("Sound/General/title.wav")
                                    pygame.mixer.music.set_volume(0.1)
                                    pygame.mixer.music.play(-1)
                    elif game.game_started and not game.game_over:
                        if game.paused:
                            game.paused = False  # Unpause on any key, no shooting
                        elif event.key == pygame.K_p:
                            game.paused = True
                        elif event.key == pygame.K_g:
                            game.god_mode = not game.god_mode
                        elif str(event.key - pygame.K_0) in RADIO_STREAMS:
                            genre_key = str(event.key - pygame.K_0)
                            genre, stream_url = RADIO_STREAMS[genre_key]
                            if current_genre != genre:
                                pygame.mixer.music.stop()
                                try:
                                    pygame.mixer.music.load(stream_url)
                                    pygame.mixer.music.play(-1)
                                    current_genre = genre
                                    print(f"Switched to {genre} radio")
                                except pygame.error as e:
                                    print(f"Failed to load {genre} stream: {e}")
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    input_detected = True

            should_restart = update_game_state(game, frame_count, assets, input_detected, name_input)
            draw_screen(game, frame_count, screen, assets)

            if should_restart or (fade_out_timer > 0 and fade_out_timer <= 1):
                save_game_state(game)
                break
            if fade_out_timer > 0:
                fade_out_timer -= 1

            frame_count += 1
            clock.tick(60)

        if not running:
            break

    pygame.quit()

if __name__ == "__main__":
    main()