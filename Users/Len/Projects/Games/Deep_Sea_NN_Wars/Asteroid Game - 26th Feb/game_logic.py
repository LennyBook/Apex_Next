import pygame
import random
import math
from constants import *
from game_state import GameState
from assets import load_music, save_high_scores

def update_game_state(game, frame_count, assets, input_detected=False, name_input=False):
    if not game.game_started and not game.game_over:
        game.startup_frame += 1
        game.fade_in_timer = min(game.fade_in_timer + 1, FADE_IN_DURATION)
        if not game.welcome_sound_played and assets["welcome_sounds"]:
            game.current_welcome_sound = random.choice(assets["welcome_sounds"])
            game.current_welcome_sound.play()
            game.welcome_sound_duration = int(game.current_welcome_sound.get_length() * 60)
            game.welcome_sound_played = True
            print("Welcome sound played at boot")
        if game.welcome_sound_played and game.welcome_sound_duration > 0:
            game.welcome_sound_duration -= 1
        elif game.welcome_sound_played and game.name_sound_timer > 0 and game.welcome_sound_duration <= 0:
            game.name_sound_timer -= 1
            if game.name_sound_timer == 0 and assets["name_sounds"]:
                random.choice(assets["name_sounds"]).play()
                print("Name sound played after welcome")
        
        if assets["credits_sound"] and game.player_name:
            game.name_input_idle_timer += 1 if not input_detected else 0
            if game.name_input_idle_timer >= 300:
                current_volume = pygame.mixer.music.get_volume()
                if current_volume < 1.0:
                    pygame.mixer.music.set_volume(min(1.0, current_volume + 0.0167))
            elif name_input:
                pygame.mixer.music.set_volume(0.1)
                game.name_input_idle_timer = 0
        
        if game.launch_transition:
            if game.launch_sound_duration > 0:
                game.launch_sound_duration -= 1
                center = [WIDTH // 2, HEIGHT // 2]
                for star in game.star_particles:
                    dir_x = center[0] - star["pos"][0]
                    dir_y = center[1] - star["pos"][1]
                    distance = math.sqrt(dir_x**2 + dir_y**2)
                    if game.launch_sound_duration > STAR_EXPLODE_DURATION // 2:
                        if distance > 10:
                            star["pos"][0] += star["dx"] + (dir_x / distance) * 2
                            star["pos"][1] += star["dy"] + (dir_y / distance) * 2
                            star["rotation"] += 10
                    else:
                        star["pos"][0] += -star["base_dx"] * 2
                        star["pos"][1] += -star["base_dy"] * 2
                        star["rotation"] -= 10
                if game.launch_sound_duration <= STAR_EXPLODE_DURATION // 2 and not game.ship_visible:
                    game.ship_visible = True
            if game.launch_sound_duration <= 0:
                game.game_started = True
                game.star_particles = []
                game.launch_transition = False
                if game.current_welcome_sound:
                    game.current_welcome_sound.stop()
                for sound in assets["name_sounds"]:
                    sound.stop()
                pygame.mixer.music.fadeout(500)
                load_music("Sound/Songs/background_music.wav", 0.5, fade_ms=2000)
                game.music_switched = True
                game.player_pos = [random.randint(0, WIDTH), random.randint(0, HEIGHT)]
                while any(math.dist(game.player_pos, a["pos"]) < SAFE_SPAWN_DISTANCE for a in game.asteroids):
                    game.player_pos = [random.randint(0, WIDTH), random.randint(0, HEIGHT)]
                game.player_angle = 0
                game.player_speed = 0
                game.ship_visible = True
                game.invuln_timer = 300
                print("Transition complete, game started, background music faded in, ship spawned safely")
        elif game.fade_out_timer > 0:
            game.fade_out_timer -= 1
            if game.fade_out_timer == 0:
                game.launch_transition = True
                game.spawn_star_particles()
                if assets["launch_sounds"]:
                    launch_sound = random.choice(assets["launch_sounds"])
                    launch_sound.play()
                    game.launch_sound_duration = int(launch_sound.get_length() * 60) + STAR_EXPLODE_DURATION
                    game.launch_sound_max_duration = game.launch_sound_duration
                else:
                    game.launch_sound_duration = 240 + STAR_EXPLODE_DURATION
                    game.launch_sound_max_duration = 240 + STAR_EXPLODE_DURATION
        
        game.title_idle_timer += 1 if not input_detected else 0
        
        for asteroid in game.asteroids:
            asteroid["pos"][0] += asteroid["dx"]
            asteroid["pos"][1] += asteroid["dy"]
            asteroid["pos"][0] %= WIDTH
            asteroid["pos"][1] %= HEIGHT
            asteroid["rotation"] += asteroid["rotation_speed"]
        for saucer in game.saucers[:]:
            saucer["pos"][0] += saucer["dx"]
            saucer["pos"][1] += saucer["dy"]
            saucer["pos"][0] %= WIDTH + 2 * SAUCER_SIZE
            saucer["pos"][1] %= HEIGHT + 2 * SAUCER_SIZE
            if saucer["pos"][0] < -SAUCER_SIZE:
                saucer["pos"][0] = WIDTH + SAUCER_SIZE - 1
            elif saucer["pos"][0] > WIDTH + SAUCER_SIZE:
                saucer["pos"][0] = -SAUCER_SIZE + 1
            if saucer["pos"][1] < -SAUCER_SIZE:
                saucer["pos"][1] = HEIGHT + SAUCER_SIZE - 1
            elif saucer["pos"][1] > HEIGHT + SAUCER_SIZE:
                saucer["pos"][1] = -SAUCER_SIZE + 1
        return False

    if game.paused and not game.was_paused_last_frame:
        pygame.mixer.fadeout(500)
        game.was_paused_last_frame = True
    elif not game.paused and game.was_paused_last_frame:
        pygame.mixer.music.play(-1, fade_ms=500)
        game.was_paused_last_frame = False

    if game.paused:
        return False

    if game.firing_rate > 0:
        game.firing_rate -= 1

    if game.game_started and game.ship_visible and not game.saucers and not game.game_over:
        game.spawn_saucer_intro(is_dei=True, assets=assets)
        game.spawn_saucer_intro(is_dei=False, assets=assets)

    if game.game_started and game.stop_playing_timer > 0 and not game.game_over:
        game.stop_playing_timer -= 1
        if game.stop_playing_timer == 0 and assets["stop_playing_sounds"]:
            random.choice(assets["stop_playing_sounds"]).play()
            game.stop_playing_timer = random.randint(STOP_PLAYING_DELAY, STOP_PLAYING_DELAY * 2)

    if not game.game_over:
        game.national_debt += DEBT_INCREASE_RATE

    if not game.game_over and game.respawn_timer == 0:
        keys = pygame.key.get_pressed()
        current_speed = game.base_speed
        if game.orange_man_slow_timer > 0:
            current_speed *= 0.5
            game.orange_man_slow_timer -= 1
        elif game.orange_man_boost_timer > 0:
            current_speed *= 1.5
            game.orange_man_boost_timer -= 1
        if keys[pygame.K_LEFT]:
            game.player_angle += 2
        if keys[pygame.K_RIGHT]:
            game.player_angle -= 2
        if keys[pygame.K_UP]:
            game.player_speed = 6 if game.active_power_up == "speed_boost" else current_speed
            game.spawn_thrust(game.player_pos, math.radians(game.player_angle))
        else:
            game.player_speed = max(game.player_speed - 0.1, 0)
        if keys[pygame.K_SPACE] and game.firing_rate <= 0 and len(game.bullets) < MAX_BULLETS:
            dx = game.bullet_speed * math.cos(math.radians(game.player_angle))
            dy = -game.bullet_speed * math.sin(math.radians(game.player_angle))
            bullet_color = GREEN if game.active_power_up == "bullet_blast" else WHITE
            game.bullets.append({"pos": [game.player_pos[0], game.player_pos[1]], "dx": dx, "dy": dy, "color": bullet_color})
            if game.double_bullets:
                offset = 5
                game.bullets.append({"pos": [game.player_pos[0] + offset * math.cos(math.radians(game.player_angle + 90)),
                                            game.player_pos[1] - offset * math.sin(math.radians(game.player_angle + 90))],
                                    "dx": dx, "dy": dy, "color": bullet_color})
                game.bullets.append({"pos": [game.player_pos[0] - offset * math.cos(math.radians(game.player_angle + 90)),
                                            game.player_pos[1] + offset * math.sin(math.radians(game.player_angle + 90))],
                                    "dx": dx, "dy": dy, "color": bullet_color})
            if assets["shoot_sound"] and not game.game_over:
                assets["shoot_sound"].play()
            game.firing_rate = 3 if game.active_power_up == "fast_fire" else game.base_firing_rate
        game.player_pos[0] += game.player_speed * math.cos(math.radians(game.player_angle))
        game.player_pos[1] -= game.player_speed * math.sin(math.radians(game.player_angle))
        game.player_pos[0] %= WIDTH
        game.player_pos[1] %= HEIGHT

        if game.meme_timer > 0:
            game.meme_timer -= 1
            if game.meme_timer <= 0 and not game.meme_image:
                game.meme_image = random.choice(list(assets["meme_images"].values()))
                game.meme_pos = [random.randint(100, WIDTH - 100), random.randint(100, HEIGHT - 100)]
                game.meme_alpha = 255
                game.meme_fade_timer = MEME_FADE_DURATION
                if assets["safespace_spawn_sounds"] and not game.game_over:
                    random.choice(assets["safespace_spawn_sounds"]).play()
        if game.meme_image:
            if game.meme_fade_timer > 0:
                game.meme_fade_timer -= 1
                game.meme_alpha = int((game.meme_fade_timer / MEME_FADE_DURATION) * 255)
            else:
                game.meme_image = None
                game.meme_timer = random.randint(300, 600)
        if game.meme_image and game.meme_pos:
            meme_rect = game.meme_image.get_rect(center=game.meme_pos)
            ship_rect = pygame.Rect(game.player_pos[0] - PLAYER_SIZE, game.player_pos[1] - PLAYER_SIZE, PLAYER_SIZE * 2, PLAYER_SIZE * 2)
            game.in_safe_space = ship_rect.colliderect(meme_rect)
            if game.in_safe_space:
                game.safe_space_timer += 1
                game.score -= 100
                game.usaid_funding += 1_000_000
                game.cnn_funding += 500_000
                game.national_debt += 1_500_000
                if game.safe_space_timer >= SAFE_SPACE_DELAY and assets["safespace_hover_sounds"] and not game.game_over:
                    random.choice(assets["safespace_hover_sounds"]).play()
                    game.safe_space_timer = 0
            else:
                game.safe_space_timer = 0

    game.bullets = [b for b in game.bullets if 0 <= b["pos"][0] <= WIDTH and 0 <= b["pos"][1] <= HEIGHT]
    for bullet in game.bullets[:]:
        bullet["pos"][0] += bullet["dx"]
        bullet["pos"][1] += bullet["dy"]

    for asteroid in game.asteroids:
        asteroid["pos"][0] += asteroid["dx"]
        asteroid["pos"][1] += asteroid["dy"]
        asteroid["pos"][0] %= WIDTH
        asteroid["pos"][1] %= HEIGHT
        asteroid["rotation"] += asteroid["rotation_speed"]

    for particle in game.thrust_particles[:]:
        particle["pos"][0] += particle["dx"]
        particle["pos"][1] += particle["dy"]
        particle["timer"] -= 1
        if particle["timer"] <= 0:
            game.thrust_particles.remove(particle)

    for particle in game.explosion_particles[:]:
        particle["pos"][0] += particle["dx"]
        particle["pos"][1] += particle["dy"]
        particle["timer"] -= 1
        if particle["timer"] <= 0:
            game.explosion_particles.remove(particle)

    if not game.game_over:
        game.saucer_spawn_counter += 1
        if game.saucer_spawn_counter >= 300:
            game.spawn_saucer(assets=assets)
            game.saucer_spawn_counter = 0
        special_ufos = ["jesus", "orangemanbad", "pharma", "isis"]
        normal_ufos = ["usaid", "cnn", "dei"]
        normal_sound_channel = pygame.mixer.Channel(1)
        for ufo in [game.saucer, game.jesus_ufo, game.climate_ufo, game.orange_man_ufo, game.pharma_ufo, game.dei_ufo, game.isis_ufo]:
            if ufo:
                ufo["pos"][0] += ufo["dx"]
                ufo["pos"][1] += ufo["dy"]
                ufo["timer"] -= 1
                ufo_type = next((t for t, u in [("jesus", game.jesus_ufo), ("climatecrisis", game.climate_ufo), 
                                                ("orangemanbad", game.orange_man_ufo), ("pharma", game.pharma_ufo), 
                                                ("dei", game.dei_ufo), ("isis", game.isis_ufo), 
                                                ("usaid" if ufo.get("is_dei", False) else "cnn", game.saucer)] 
                                if u == ufo), None)
                on_screen = 0 <= ufo["pos"][0] <= WIDTH and 0 <= ufo["pos"][1] <= HEIGHT
                if on_screen and "spawned_sound" not in ufo and ufo_type:
                    if ufo_type in special_ufos and assets["ufo_sound_map"][ufo_type]["spawn"] and not game.game_over:
                        sound = random.choice(assets["ufo_sound_map"][ufo_type]["spawn"])
                        sound.play()
                        pan = ufo["pos"][0] / WIDTH  # 0 (left) to 1 (right)
                        sound.set_volume(1 - pan, pan)  # Left, right volume
                        ufo["spawned_sound"] = True
                    elif ufo_type in normal_ufos and assets["ufo_sound_map"][ufo_type]["spawn"] and not game.game_over:
                        normal_sound = random.choice(assets["ufo_sound_map"][ufo_type]["spawn"])
                        normal_sound_channel.play(normal_sound, loops=-1)
                        pan = ufo["pos"][0] / WIDTH
                        normal_sound_channel.set_volume(1 - pan, pan)
                        ufo["spawned_sound"] = True
                        ufo["normal_sound"] = normal_sound
                elif on_screen and "spawned_sound" in ufo and ufo_type in normal_ufos:
                    pan = ufo["pos"][0] / WIDTH
                    normal_sound_channel.set_volume(1 - pan, pan)  # Update panning
                elif not on_screen and "spawned_sound" in ufo and ufo_type in normal_ufos:
                    normal_sound_channel.stop()
                    del ufo["spawned_sound"]
                    if "normal_sound" in ufo:
                        del ufo["normal_sound"]
                if ufo["timer"] <= 0 or ufo["pos"][0] < -SAUCER_SIZE or ufo["pos"][0] > WIDTH + SAUCER_SIZE:
                    if ufo_type in normal_ufos and "spawned_sound" in ufo:
                        normal_sound_channel.stop()
                    if ufo == game.saucer:
                        game.saucer = None
                    elif ufo == game.jesus_ufo:
                        game.jesus_ufo = None
                    elif ufo == game.climate_ufo:
                        game.climate_ufo = None
                    elif ufo == game.orange_man_ufo:
                        game.orange_man_ufo = None
                    elif ufo == game.pharma_ufo:
                        game.pharma_ufo = None
                    elif ufo == game.dei_ufo:
                        game.dei_ufo = None
                    elif ufo == game.isis_ufo:
                        game.isis_ufo = None

    if game.ufo_hit_timer > 0:
        game.ufo_hit_timer -= 1
        if game.ufo_hit_timer == 0 and not game.game_over:
            if game.ufo_hit_type == "usaid" and assets["ufo_sound_map"]["usaid"]["shot"]:
                random.choice(assets["ufo_sound_map"]["usaid"]["shot"]).play()
            elif game.ufo_hit_type == "cnn" and assets["ufo_sound_map"]["cnn"]["shot"]:
                random.choice(assets["ufo_sound_map"]["cnn"]["shot"]).play()
            elif game.ufo_hit_type == "jesus" and assets["ufo_sound_map"]["jesus"]["shot"]:
                random.choice(assets["ufo_sound_map"]["jesus"]["shot"]).play()
            elif game.ufo_hit_type == "climatecrisis" and assets["ufo_sound_map"]["climatecrisis"]["shot"]:
                random.choice(assets["ufo_sound_map"]["climatecrisis"]["shot"]).play()
            elif game.ufo_hit_type == "orangemanbad" and assets["ufo_sound_map"]["orangemanbad"]["shot"]:
                random.choice(assets["ufo_sound_map"]["orangemanbad"]["shot"]).play()
            elif game.ufo_hit_type == "pharma" and assets["ufo_sound_map"]["pharma"]["shot"]:
                random.choice(assets["ufo_sound_map"]["pharma"]["shot"]).play()
            elif game.ufo_hit_type == "dei" and assets["ufo_sound_map"]["dei"]["shot"]:
                random.choice(assets["ufo_sound_map"]["dei"]["shot"]).play()
            elif game.ufo_hit_type == "isis" and assets["ufo_sound_map"]["isis"]["shot"]:
                random.choice(assets["ufo_sound_map"]["isis"]["shot"]).play()
            game.ufo_hit_type = None

    if not game.game_over:
        for bullet in game.bullets[:]:
            bullet_removed = False
            for asteroid in game.asteroids[:]:
                if math.dist(bullet["pos"], asteroid["pos"]) < asteroid["size"]:
                    game.bullets.remove(bullet)
                    bullet_removed = True
                    game.asteroid_kills += 1
                    game.score += 10 * max(1, game.combo_count)
                    game.combo_count += 1
                    game.combo_timer = 300
                    sound = assets["break_large"] if asteroid["size"] == ASTEROID_SIZES[0] else assets["break_medium"] if asteroid["size"] == ASTEROID_SIZES[1] else assets["break_small"]
                    if sound and not game.game_over:
                        sound.play()
                    if asteroid["size"] > ASTEROID_SIZES[-1]:
                        next_size = ASTEROID_SIZES[ASTEROID_SIZES.index(asteroid["size"]) + 1]
                        game.spawn_asteroid(next_size, asteroid["pos"])
                        game.spawn_asteroid(next_size, asteroid["pos"])
                    game.asteroids.remove(asteroid)
                    while game.asteroid_kills >= 3 and len(game.asteroids) < MAX_ASTEROIDS:
                        game.spawn_asteroid(ASTEROID_SIZES[0])
                        game.asteroid_kills -= 3
                    break
            if bullet_removed:
                continue

            ufo_list = [
                ("usaid" if game.saucer and game.saucer.get("is_dei", False) else "cnn", game.saucer),
                ("jesus", game.jesus_ufo), ("climatecrisis", game.climate_ufo),
                ("orangemanbad", game.orange_man_ufo), ("pharma", game.pharma_ufo),
                ("dei", game.dei_ufo), ("isis", game.isis_ufo)
            ]
            for ufo_type, ufo in ufo_list:
                if ufo and -SAUCER_SIZE <= ufo["pos"][0] <= WIDTH + SAUCER_SIZE and -SAUCER_SIZE <= ufo["pos"][1] <= HEIGHT + SAUCER_SIZE:
                    distance = math.dist(bullet["pos"], ufo["pos"])
                    if distance < SAUCER_SIZE:
                        print(f"Hit detected: {ufo_type} at {ufo['pos']} with bullet at {bullet['pos']}, distance={distance}")
                        game.bullets.remove(bullet)
                        game.score += 50 * max(1, game.combo_count)
                        game.combo_count += 1
                        game.combo_timer = 300
                        game.ufo_kills[ufo_type] += 1
                        game.total_ufo_kills += 1
                        if game.total_ufo_kills % 10 == 0 and assets["reward_sounds"]:
                            random.choice(assets["reward_sounds"]).play()
                        if assets["ufo_hit_sound"] and not game.game_over:
                            assets["ufo_hit_sound"].play()
                            game.ufo_hit_timer = UFO_HIT_DELAY
                            game.ufo_hit_type = ufo_type
                        game.spawn_explosion(ufo["pos"], colorful=True)
                        despawn_map = {
                            "usaid": "saucer", "cnn": "saucer",
                            "jesus": "jesus_ufo", "climatecrisis": "climate_ufo",
                            "orangemanbad": "orange_man_ufo", "pharma": "pharma_ufo",
                            "dei": "dei_ufo", "isis": "isis_ufo"
                        }
                        attr_name = despawn_map[ufo_type]
                        setattr(game, attr_name, None)
                        if ufo_type in ["usaid", "cnn"]:
                            if ufo_type == "usaid":
                                game.usaid_text = "U.S.A.I.D Funding Denied and Reduced"
                                game.usaid_timer = FADE_DURATION
                                game.usaid_funding -= 100_000_000_000
                                game.national_debt -= 100_000_000_000
                                game.headline_text = random.choice(DEI_HEADLINES)
                                game.headline_color = "rainbow"
                            else:
                                game.cnn_text = "Deep State Reach Reduced"
                                game.cnn_timer = FADE_DURATION
                                game.cnn_funding -= 100_000_000
                                game.national_debt -= 100_000_000
                                game.headline_text = random.choice(CNN_HEADLINES)
                                game.headline_color = RED
                            game.headline_timer = FADE_DURATION
                        else:
                            game.national_debt -= 50_000_000_000
                        if game.score % 500 < 50:
                            game.spawn_power_up()
                        print(f"{ufo_type} destroyed and despawned as {attr_name}")
                        break
                    else:
                        print(f"No hit: {ufo_type} at {ufo['pos']} with bullet at {bullet['pos']}, distance={distance}")

        if game.usaid_funding <= 0 and game.cnn_funding <= 0 and not game.game_over:
            game.game_over = True
            game.game_over_input_timer = 0
            game.game_over_delay_timer = GAME_OVER_DELAY
            game.saucers = []
            game.high_scores[game.player_name] = max(game.high_scores.get(game.player_name, 0), game.score)
            save_high_scores(game.high_scores)
            print("Victory! USAID and CNN funding reduced to 0!")

        if not game.game_over and game.respawn_timer == 0 and not game.god_mode and game.invuln_timer == 0 and not game.in_safe_space:
            ship_rect = pygame.Rect(game.player_pos[0] - PLAYER_SIZE, game.player_pos[1] - PLAYER_SIZE, PLAYER_SIZE * 2, PLAYER_SIZE * 2)
            for asteroid in game.asteroids:
                if math.dist(game.player_pos, asteroid["pos"]) < (PLAYER_SIZE + asteroid["size"]):
                    game.death_positions.append(game.player_pos.copy())
                    game.spawn_explosion(game.player_pos, colorful=True)
                    game.lives -= 1
                    if assets["fail_sound"] and not game.game_over:
                        assets["fail_sound"].play()
                    game.deep_state_timer = FADE_DURATION
                    game.respawn_timer = 240
                    if game.lives <= 0:
                        game.game_over = True
                        game.game_over_input_timer = 0
                        game.game_over_delay_timer = GAME_OVER_DELAY
                        game.saucers = []
                        game.high_scores[game.player_name] = max(game.high_scores.get(game.player_name, 0), game.score)
                        save_high_scores(game.high_scores)
                    break
            for ufo in [game.saucer, game.jesus_ufo, game.climate_ufo, game.orange_man_ufo, game.pharma_ufo, game.dei_ufo, game.isis_ufo]:
                if ufo:
                    ufo_rect = pygame.Rect(ufo["pos"][0] - SAUCER_SIZE, ufo["pos"][1] - SAUCER_SIZE, SAUCER_SIZE * 2, SAUCER_SIZE * 2)
                    if ship_rect.colliderect(ufo_rect):
                        print(f"Ship collided with UFO at {ufo['pos']}")
                        game.death_positions.append(game.player_pos.copy())
                        game.spawn_explosion(game.player_pos, colorful=True)
                        game.lives -= 1
                        if assets["collision_sounds"] and not game.game_over:
                            random.choice(assets["collision_sounds"]).play()
                        if assets["fail_sound"] and not game.game_over:
                            assets["fail_sound"].play()
                        if assets["self_cancel_sounds"] and not game.game_over:
                            random.choice(assets["self_cancel_sounds"]).play()
                        game.deep_state_timer = FADE_DURATION
                        game.respawn_timer = 240
                        ufo_type = next((t for t, u in [("jesus", game.jesus_ufo), ("climatecrisis", game.climate_ufo), 
                                                        ("orangemanbad", game.orange_man_ufo), ("pharma", game.pharma_ufo), 
                                                        ("dei", game.dei_ufo), ("isis", game.isis_ufo), 
                                                        ("usaid" if ufo.get("is_dei", False) else "cnn", game.saucer)] 
                                        if u == ufo), None)
                        game.spawn_explosion(ufo["pos"], colorful=True)
                        despawn_map = {
                            "usaid": "saucer", "cnn": "saucer",
                            "jesus": "jesus_ufo", "climatecrisis": "climate_ufo",
                            "orangemanbad": "orange_man_ufo", "pharma": "pharma_ufo",
                            "dei": "dei_ufo", "isis": "isis_ufo"
                        }
                        attr_name = despawn_map[ufo_type]
                        setattr(game, attr_name, None)
                        game.ufo_kills[ufo_type] += 1
                        game.total_ufo_kills += 1
                        if game.total_ufo_kills % 10 == 0 and assets["reward_sounds"]:
                            random.choice(assets["reward_sounds"]).play()
                        print(f"{ufo_type} destroyed and despawned as {attr_name} on ship collision")
                        if game.lives <= 0:
                            game.game_over = True
                            game.game_over_input_timer = 0
                            game.game_over_delay_timer = GAME_OVER_DELAY
                            game.saucers = []
                            game.high_scores[game.player_name] = max(game.high_scores.get(game.player_name, 0), game.score)
                            save_high_scores(game.high_scores)
                        break

    if not game.game_over and not game.asteroids and not game.explosion_particles and game.respawn_timer == 0:
        for _ in range(min(5, MAX_ASTEROIDS - len(game.asteroids))):
            game.spawn_asteroid(ASTEROID_SIZES[0])

    if game.respawn_timer > 0:
        game.respawn_timer -= 1
        if game.respawn_timer == 0 and game.lives > 0:
            game.player_pos = [random.randint(0, WIDTH), random.randint(0, HEIGHT)]
            while any(math.dist(game.player_pos, a["pos"]) < SAFE_SPAWN_DISTANCE for a in game.asteroids):
                game.player_pos = [random.randint(0, WIDTH), random.randint(0, HEIGHT)]
            game.player_angle = 0
            game.player_speed = 0
            game.ship_visible = True
            game.explosion_particles = []
            game.invuln_timer = 300
            print("Ship respawned safely with 5s invulnerability")

    if game.invuln_timer > 0:
        game.invuln_timer -= 1

    if game.combo_timer > 0:
        game.combo_timer -= 1
        if game.combo_timer == 0:
            game.combo_count = 0

    if game.game_over and game.game_over_delay_timer > 0:
        game.game_over_delay_timer -= 1
        if game.game_over_delay_timer == 0:
            game.game_over_fade_timer = GAME_OVER_FADE_DURATION
            if assets["game_over_songs"] and not game.game_over_music_played:
                pygame.mixer.music.stop()
                pygame.mixer.Channel(1).stop()  # Stop normal UFO sounds
                song_path = random.choice(assets["game_over_songs"])
                game.game_over_song_length = load_music(song_path, 0.5)
                game.game_over_music_played = True
                print("Game over music played, fade out started")
    elif game.game_over and game.game_over_fade_timer > 0:
        game.game_over_fade_timer -= 1
        if game.game_over_fade_timer == 0:
            game.game_over_display_timer = GAME_OVER_DISPLAY_DELAY
    elif game.game_over and game.game_over_display_timer > 0:
        game.game_over_display_timer -= 1
        if game.game_over_display_timer <= 0 and game.game_over_song_length > 0:
            game.game_over_song_length -= 1
            if game.game_over_song_length <= 0:
                pygame.mixer.music.fadeout(MP3_FADE_OUT)
                return True
    return False