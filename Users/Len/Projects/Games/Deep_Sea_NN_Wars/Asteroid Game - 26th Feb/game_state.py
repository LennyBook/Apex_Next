import random
import math
from constants import *
from assets import load_high_scores

class GameState:
    def __init__(self, player_name=""):
        self.player_name = player_name
        self.high_scores = load_high_scores()
        self.fade_in_timer = 0
        self.fade_out_timer = 0
        self.game_over_fade_timer = 0
        self.game_over_display_timer = 0
        self.game_over_delay_timer = 0
        self.welcome_sound_played = False
        self.game_started = False
        self.name_sound_timer = STARTUP_SOUND_GAP
        self.welcome_sound_duration = 0
        self.current_welcome_sound = None
        self.god_mode = False
        self.game_over_song_length = 0
        self.launch_transition = False
        self.launch_sound_duration = 0
        self.launch_sound_max_duration = 0
        self.star_particles = []
        self.paused = False
        self.was_paused_last_frame = False  # Track pause state for audio
        self.total_ufo_kills = 0
        self.ufo_collision_sound_pending = None
        self.ufo_sounds_playing = {"cnn": None, "usaid": None, "jesus": None, "climatecrisis": None, "orangemanbad": None, "pharma": None, "dei": None, "isis": None}
        self.title_idle_timer = 0
        self.gameplay_idle_timer = 0
        self.name_input_idle_timer = 0  # Tracks idle time after name input
        self.reset()

    def reset(self):
        self.player_pos = [WIDTH // 2, HEIGHT // 2]
        self.player_angle = 0
        self.player_speed = 0
        self.lives = 3
        self.invuln_timer = 0
        self.base_speed = 3
        self.ship_visible = False
        self.bullets = []
        self.bullet_speed = BULLET_SPEED_BASE
        self.firing_rate = 0
        self.base_firing_rate = 10
        self.asteroids = []
        self.saucer = None
        self.jesus_ufo = None
        self.climate_ufo = None
        self.orange_man_ufo = None
        self.pharma_ufo = None
        self.dei_ufo = None
        self.isis_ufo = None
        self.saucers = []
        self.saucer_spawn_counter = 0
        self.power_ups = []
        self.power_up_timer = 0
        self.active_power_up = None
        self.double_bullets = False
        self.explosion_particles = []
        self.thrust_particles = []
        self.score = 0
        self.combo_count = 0
        self.combo_timer = 0
        self.game_over = False
        self.game_over_input_timer = 0
        self.game_over_music_played = False
        self.respawn_timer = 0
        self.ufo_kills = {"cnn": 0, "usaid": 0, "jesus": 0, "climatecrisis": 0, "orangemanbad": 0, "pharma": 0, "dei": 0, "isis": 0}
        self.ufo_hit_timer = 0
        self.ufo_hit_type = None
        self.asteroid_kills = 0
        self.ufo_spawn_count = 0
        self.dei_color_timer = 0
        self.dei_current_color = BLUE
        self.start_prompt_timer = 0
        self.startup_frame = 0
        self.startup_sound_stage = 0
        self.name_sound_timer = STARTUP_SOUND_GAP if not self.game_started else 0
        self.headline_timer = 0
        self.headline_text = None
        self.headline_color = WHITE
        self.deep_state_timer = 0
        self.usaid_timer = 0
        self.power_up_text_timer = 0
        self.power_up_text = None
        self.power_up_text_color = WHITE
        self.satire_timer = random.randint(900, 1200)
        self.satire_text = None
        self.satire_pos = [0, 0]
        self.orange_man_timer = random.randint(600, 3600)
        self.orange_man_text = None
        self.orange_man_pos = None
        self.orange_man_slow_timer = 0
        self.orange_man_boost_timer = 0
        self.meme_timer = 1800
        self.meme_image = None
        self.meme_pos = [0, 0]
        self.meme_alpha = 255
        self.meme_fade_timer = 0
        self.meme_score_timer = 0
        self.safe_space_timer = 0
        self.satire_score_timer = 0
        self.used_satire_quotes = []
        self.game_started = False
        self.music_switched = False
        self.asteroid_speed = ASTEROID_SPEED_BASE
        self.death_positions = []
        self.usaid_funding = 1_000_000_000_000
        self.cnn_funding = 50_000_000_000
        self.usaid_funding_timer = 0
        self.cnn_funding_timer = 0
        self.usaid_message_timer = 0
        self.cnn_message_timer = 0
        self.in_safe_space = False
        self.stop_playing_timer = STOP_PLAYING_DELAY
        self.national_debt = 36_000_000_000_000
        self.unfunded_liabilities = 45_000_000_000_000
        self.title_idle_timer = 0
        self.gameplay_idle_timer = 0
        self.name_input_idle_timer = 0
        for _ in range(5):
            self.spawn_asteroid(ASTEROID_SIZES[0])

    def spawn_asteroid(self, size, pos=None):
        if len(self.asteroids) >= MAX_ASTEROIDS:
            return
        if pos is None:
            pos = [random.randint(0, WIDTH), random.randint(0, HEIGHT)]
            while math.dist(pos, [WIDTH // 2, HEIGHT // 2]) < SAFE_SPAWN_DISTANCE:
                pos = [random.randint(0, WIDTH), random.randint(0, HEIGHT)]
        angle = random.uniform(0, 2 * math.pi)
        speed = random.uniform(1, self.asteroid_speed)
        dx = speed * math.cos(angle)
        dy = speed * math.sin(angle)
        num_points = random.randint(8, 12)
        points = [[size * random.uniform(0.7, 1.3) * math.cos(math.radians(i * 360 / num_points)),
                   size * random.uniform(0.7, 1.3) * math.sin(math.radians(i * 360 / num_points))]
                  for i in range(num_points)]
        self.asteroids.append({"pos": pos, "size": size, "dx": dx, "dy": dy, "rotation": 0, "rotation_speed": random.uniform(-2, 2), "points": points})

    def spawn_saucer(self, assets):
        active_ufos = sum(1 for ufo in [self.saucer, self.jesus_ufo, self.climate_ufo, self.orange_man_ufo, self.pharma_ufo, self.dei_ufo, self.isis_ufo] if ufo is not None)
        if active_ufos >= MAX_UFOS:
            return
        self.ufo_spawn_count += 1
        ufo_types = ["usaid", "cnn", "jesus", "climatecrisis", "orangemanbad", "pharma", "dei", "isis"]
        ufo_type = random.choice(ufo_types)
        pos = [-SAUCER_SIZE, random.randint(50, HEIGHT - 50)] if random.choice([0, 1]) == 0 else [WIDTH + SAUCER_SIZE, random.randint(50, HEIGHT - 50)]
        dx = SAUCER_SPEED if pos[0] < 0 else -SAUCER_SPEED
        ufo_data = {"pos": pos, "dx": dx, "dy": random.uniform(-0.5, 0.5), "timer": 900}
        if ufo_type == "usaid" and self.saucer is None:
            ufo_data["is_dei"] = True
            self.saucer = ufo_data
        elif ufo_type == "cnn" and self.saucer is None:
            ufo_data["is_dei"] = False
            self.saucer = ufo_data
        elif ufo_type == "jesus" and self.jesus_ufo is None:
            self.jesus_ufo = ufo_data
        elif ufo_type == "climatecrisis" and self.climate_ufo is None:
            self.climate_ufo = ufo_data
        elif ufo_type == "orangemanbad" and self.orange_man_ufo is None:
            self.orange_man_ufo = ufo_data
        elif ufo_type == "pharma" and self.pharma_ufo is None:
            self.pharma_ufo = ufo_data
        elif ufo_type == "dei" and self.dei_ufo is None:
            self.dei_ufo = ufo_data
        elif ufo_type == "isis" and self.isis_ufo is None:
            self.isis_ufo = ufo_data
        if assets["ufo_sound_map"][ufo_type]["spawn"] and not self.game_over:
            random.choice(assets["ufo_sound_map"][ufo_type]["spawn"]).play()

    def spawn_saucer_intro(self, is_dei=None, assets=None):
        if is_dei is None:
            is_dei = random.choice([True, False])
        pos = [-SAUCER_SIZE, random.randint(50, HEIGHT - 50)] if random.choice([0, 1]) == 0 else [WIDTH + SAUCER_SIZE, random.randint(50, HEIGHT - 50)]
        dx = SAUCER_SPEED if pos[0] < 0 else -SAUCER_SPEED
        self.saucers.append({"pos": pos, "dx": dx, "dy": random.uniform(-0.5, 0.5), "is_dei": is_dei})
        if assets["ufo_sound_map"]["usaid" if is_dei else "cnn"]["spawn"] and not self.game_over:
            random.choice(assets["ufo_sound_map"]["usaid" if is_dei else "cnn"]["spawn"]).play()

    def spawn_explosion(self, pos, colorful=False):
        for _ in range(PARTICLE_COUNT):
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(1, 7.5 if colorful else 4.5)
            color = random.choice(RAINBOW_COLORS) if colorful else WHITE
            self.explosion_particles.append({"pos": pos.copy(), "dx": speed * math.cos(angle), "dy": speed * math.sin(angle), "timer": EXPLOSION_DURATION, "color": color})

    def spawn_thrust(self, pos, angle):
        for _ in range(THRUST_PARTICLE_COUNT):
            offset_angle = angle + random.uniform(-0.2, 0.2)
            speed = random.uniform(1, 3)
            self.thrust_particles.append({"pos": pos.copy(), "dx": -speed * math.cos(offset_angle), "dy": speed * math.sin(offset_angle), "timer": 20})
        for _ in range(THRUST_PARTICLE_COUNT // 2):
            offset_angle = angle + random.uniform(0.3, 0.5)
            speed = random.uniform(1, 2.5)
            self.thrust_particles.append({"pos": pos.copy(), "dx": -speed * math.cos(offset_angle), "dy": speed * math.sin(offset_angle), "timer": 15})
        for _ in range(THRUST_PARTICLE_COUNT // 2):
            offset_angle = angle + random.uniform(0.6, 0.8)
            speed = random.uniform(1, 2)
            self.thrust_particles.append({"pos": pos.copy(), "dx": -speed * math.cos(offset_angle), "dy": speed * math.sin(offset_angle), "timer": 12})
        for _ in range(THRUST_PARTICLE_COUNT // 2):
            offset_angle = angle + random.uniform(-0.5, -0.3)
            speed = random.uniform(1, 2.5)
            self.thrust_particles.append({"pos": pos.copy(), "dx": -speed * math.cos(offset_angle), "dy": speed * math.sin(offset_angle), "timer": 15})
        for _ in range(THRUST_PARTICLE_COUNT // 2):
            offset_angle = angle + random.uniform(-0.8, -0.6)
            speed = random.uniform(1, 2)
            self.thrust_particles.append({"pos": pos.copy(), "dx": -speed * math.cos(offset_angle), "dy": speed * math.sin(offset_angle), "timer": 12})

    def spawn_power_up(self):
        pos = [random.randint(0, WIDTH), random.randint(0, HEIGHT)]
        power_type = random.choice(["fast_fire", "speed_boost", "bullet_blast", "shield"])
        self.power_ups.append({"pos": pos, "type": power_type})
        self.power_up_text_timer = FADE_DURATION
        self.power_up_text_color = {"fast_fire": YELLOW, "speed_boost": RED, "bullet_blast": GREEN, "shield": BLUE}[power_type]
        self.double_bullets = True
        self.power_up_text = f"{power_type.replace('_', ' ').title()} Activated!"

    def spawn_star_particles(self):
        self.star_particles = []
        for _ in range(200):
            angle = random.uniform(0, 2 * math.pi)
            radius = random.uniform(50, max(WIDTH, HEIGHT))
            speed = random.uniform(5, 15)
            x = WIDTH // 2 + radius * math.cos(angle)
            y = HEIGHT // 2 + radius * math.sin(angle)
            dx = -speed * math.cos(angle)
            dy = -speed * math.sin(angle)
            self.star_particles.append({"pos": [x, y], "dx": dx, "dy": dy, "base_dx": dx, "base_dy": dy, "rotation": 0, "size": random.randint(1, 3)})
        print(f"Spawned {len(self.star_particles)} star particles")