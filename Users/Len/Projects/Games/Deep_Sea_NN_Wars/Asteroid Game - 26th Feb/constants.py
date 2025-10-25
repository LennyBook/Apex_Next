import pygame

pygame.init()
pygame.mixer.init()

WIDTH, HEIGHT = 1920, 1080
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Deep CNN Wars")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
YELLOW = (255, 255, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
ORANGE = (255, 165, 0)
INDIGO = (75, 0, 130)
VIOLET = (238, 130, 238)
PINK = (255, 105, 180)
MAUVE = (224, 176, 255)
RAINBOW_COLORS = [RED, ORANGE, YELLOW, GREEN, BLUE, INDIGO, VIOLET, PINK, MAUVE]

PLAYER_SIZE = 35
BULLET_SPEED_BASE = 10
ASTEROID_SIZES = [40, 20, 10]
ASTEROID_SPEED_BASE = 2
SAUCER_SIZE = 37.5
SAUCER_SPEED = 2.8125

EXPLOSION_DURATION = 72
PARTICLE_COUNT = 100
THRUST_PARTICLE_COUNT = 15
FADE_DURATION = 900
GAMEOVER_DURATION = 300
MAX_BULLETS = 50
MAX_ASTEROIDS = 20
MAX_UFOS = 3
TEXT_SPACING = 60
START_DELAY = 300
ENTER_DELAY = 180
ORANGE_MAN_SLOW_DURATION = 900
ORANGE_MAN_BOOST_DURATION = 900
MEME_SCORE_INTERVAL = 120
FUNDING_INCREASE_INTERVAL = 600
FUNDING_MESSAGE_INTERVAL = 300
SAFE_SPACE_DELAY = 180
STOP_PLAYING_DELAY = 18000
STARTUP_SOUND_GAP = 60
DEBT_INCREASE_RATE = 1000000
US_POPULATION = 345000000
US_HOUSEHOLDS = 130000000
GAME_OVER_INPUT_DELAY = 180
UFO_HIT_DELAY = 10
NAME_SOUND_DELAY = 600
FADE_IN_DURATION = 120
TITLE_FADE_OUT = 120
GAME_OVER_FADE_DURATION = 120
GAME_OVER_DISPLAY_DELAY = 600
GAME_OVER_DELAY = 180
MP3_FADE_OUT = 180
GAME_OVER_TEXT_Y = HEIGHT // 6
STATS_SPACING = 20
SAFE_SPAWN_DISTANCE = 200
MEME_FADE_DURATION = 900
STAR_EXPLODE_DURATION = 120

font = pygame.font.Font(None, 45)
large_font = pygame.font.Font(None, 90)
headline_font = pygame.font.Font(None, 48)
welcome_font = pygame.font.Font(None, 90)
message_font = pygame.font.Font(None, 48)
satire_font = pygame.font.Font(None, 48)
debt_font = pygame.font.Font(None, 24)

HIGH_SCORE_FILE = "high_scores.json"
CNN_HEADLINES = ["Trump imposes 25% tariff on steel imports", "Measles outbreak doubles in West Texas", "Elon Musk tapped for federal cost-cutting"]
DEI_HEADLINES = ["US pressures UN to drop DEI language", "NASA DEI purge hits space scientists", "Ohio University DEI centers at risk"]
SATIRE_QUOTES = ["DEI: Diversity Equals Incompetence", "Fake News: Where facts go to vacation", "CNN: Completely Not News anymore"]