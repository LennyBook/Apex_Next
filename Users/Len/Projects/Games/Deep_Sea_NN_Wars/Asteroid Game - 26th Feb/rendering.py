import pygame
import math
from constants import *

def draw_screen(game, frame_count, screen, assets):
    screen.fill(BLACK)
    print(f"Drawing frame {frame_count}: game_started={game.game_started}, game_over={game.game_over}, launch_transition={game.launch_transition}")

    if game.launch_transition:
        for star in game.star_particles:
            x, y = int(star["pos"][0]), int(star["pos"][1])
            pygame.draw.circle(screen, WHITE, (x, y), star["size"])
            offset_x = 5 * math.cos(math.radians(star["rotation"]))
            offset_y = 5 * math.sin(math.radians(star["rotation"]))
            pygame.draw.circle(screen, WHITE, (int(x + offset_x), int(y + offset_y)), max(1, star["size"] - 1))
        fade_surface = pygame.Surface((WIDTH, HEIGHT))
        fade_surface.fill(BLACK)
        if game.launch_sound_duration <= STAR_EXPLODE_DURATION // 2:
            fade_alpha = int((STAR_EXPLODE_DURATION // 2 - game.launch_sound_duration) / (STAR_EXPLODE_DURATION // 2) * 255)
        else:
            fade_alpha = 0
        fade_surface.set_alpha(fade_alpha)
        screen.blit(fade_surface, (0, 0))

        if game.ship_visible:
            nose = [game.player_pos[0] + PLAYER_SIZE * math.cos(math.radians(game.player_angle)),
                    game.player_pos[1] - PLAYER_SIZE * math.sin(math.radians(game.player_angle))]
            left_fin = [game.player_pos[0] + PLAYER_SIZE * 0.5 * math.cos(math.radians(game.player_angle + 135)),
                        game.player_pos[1] - PLAYER_SIZE * 0.5 * math.sin(math.radians(game.player_angle + 135))]
            right_fin = [game.player_pos[0] + PLAYER_SIZE * 0.5 * math.cos(math.radians(game.player_angle - 135)),
                         game.player_pos[1] - PLAYER_SIZE * 0.5 * math.sin(math.radians(game.player_angle - 135))]
            left_body = [game.player_pos[0] + PLAYER_SIZE * 0.8 * math.cos(math.radians(game.player_angle + 160)),
                         game.player_pos[1] - PLAYER_SIZE * 0.8 * math.sin(math.radians(game.player_angle + 160))]
            right_body = [game.player_pos[0] + PLAYER_SIZE * 0.8 * math.cos(math.radians(game.player_angle - 160)),
                          game.player_pos[1] - PLAYER_SIZE * 0.8 * math.sin(math.radians(game.player_angle - 160))]
            pygame.draw.polygon(screen, RED, [nose, left_fin, right_fin], 0)
            pygame.draw.polygon(screen, WHITE, [left_fin, left_body, right_body, right_fin], 0)
            pygame.draw.polygon(screen, BLUE, [left_body, right_body, game.player_pos], 0)

    elif not game.game_started and not game.game_over:
        for asteroid in game.asteroids:
            rotated_points = [[asteroid["pos"][0] + x * math.cos(math.radians(asteroid["rotation"])) - y * math.sin(math.radians(asteroid["rotation"])),
                              asteroid["pos"][1] + x * math.sin(math.radians(asteroid["rotation"])) + y * math.cos(math.radians(asteroid["rotation"]))]
                             for x, y in asteroid["points"]]
            pygame.draw.polygon(screen, WHITE, rotated_points, 1)
        deep_surface = welcome_font.render("DEEP CNN WARS", True, RED)
        where_surface = welcome_font.render("Where ", True, BLUE)
        truth_surface = welcome_font.render("the Truth ", True, BLUE)
        lies_surface = welcome_font.render("Lies Deep", True, BLUE)
        welcome_width = deep_surface.get_width()
        truth_width = where_surface.get_width() + truth_surface.get_width() + lies_surface.get_width()
        screen.blit(deep_surface, (WIDTH // 2 - welcome_width // 2, HEIGHT // 4 - deep_surface.get_height() // 2))
        screen.blit(where_surface, (WIDTH // 2 - truth_width // 2, HEIGHT // 4 + TEXT_SPACING))
        screen.blit(truth_surface, (WIDTH // 2 - truth_width // 2 + where_surface.get_width(), HEIGHT // 4 + TEXT_SPACING))
        screen.blit(lies_surface, (WIDTH // 2 - truth_width // 2 + where_surface.get_width() + truth_surface.get_width(), HEIGHT // 4 + TEXT_SPACING))
        if game.name_sound_timer == 0:
            prompt = font.render("What is your Name Captain?", True, WHITE)
            name_text = font.render(game.player_name, True, WHITE)
            screen.blit(prompt, (WIDTH // 2 - prompt.get_width() // 2, HEIGHT // 2 - 50))
            screen.blit(name_text, (WIDTH // 2 - name_text.get_width() // 2, HEIGHT // 2))
            if not game.launch_transition:
                cursor_timer = frame_count
                if cursor_timer % 30 < 15:
                    cursor_x = WIDTH // 2 + name_text.get_width() // 2
                    cursor_y = HEIGHT // 2 + name_text.get_height() // 2
                    pygame.draw.line(screen, WHITE, (cursor_x, cursor_y - name_text.get_height() // 2), (cursor_x, cursor_y + name_text.get_height() // 2), 2)
        fade_surface = pygame.Surface((WIDTH, HEIGHT))
        fade_surface.fill(BLACK)
        fade_alpha = 255 - int((game.fade_in_timer / FADE_IN_DURATION) * 255)
        if game.fade_out_timer > 0:
            fade_alpha = min(fade_alpha, int((game.fade_out_timer / TITLE_FADE_OUT) * 255))
        if game.title_idle_timer >= 3600:
            fade_alpha = max(fade_alpha, 204)
        fade_surface.set_alpha(fade_alpha)
        screen.blit(fade_surface, (0, 0))

    elif game.game_over and game.game_over_delay_timer > 0:
        for particle in game.explosion_particles:
            pygame.draw.rect(screen, particle["color"], [int(particle["pos"][0]), int(particle["pos"][1]), 5, 5])
        for particle in game.thrust_particles:
            pygame.draw.circle(screen, WHITE, [int(particle["pos"][0]), int(particle["pos"][1])], 2)
        for bullet in game.bullets:
            pygame.draw.circle(screen, bullet["color"], [int(bullet["pos"][0]), int(bullet["pos"][1])], 5 if game.active_power_up == "bullet_blast" else 3)
        for asteroid in game.asteroids:
            rotated_points = [[asteroid["pos"][0] + x * math.cos(math.radians(asteroid["rotation"])) - y * math.sin(math.radians(asteroid["rotation"])),
                              asteroid["pos"][1] + x * math.sin(math.radians(asteroid["rotation"])) + y * math.cos(math.radians(asteroid["rotation"]))]
                             for x, y in asteroid["points"]]
            pygame.draw.polygon(screen, WHITE, rotated_points, 1)
        debt_text = debt_font.render(f"U.S. National Debt: ${game.national_debt:,}", True, YELLOW)
        debt_per_citizen_text = debt_font.render(f"Debt per Citizen: ${(game.national_debt / US_POPULATION):,.2f}", True, YELLOW)
        debt_per_household_text = debt_font.render(f"Debt per Household: ${(game.national_debt / US_HOUSEHOLDS):,.2f}", True, YELLOW)
        unfunded_text = debt_font.render(f"Unfunded Liabilities: ${game.unfunded_liabilities:,}", True, YELLOW)
        score_text = font.render(f"Score: {game.score}", True, WHITE)
        lives_text = font.render(f"Lives: {'Infinite' if game.god_mode else game.lives}", True, WHITE)
        combo_text = font.render(f"Combo: x{game.combo_count}", True, WHITE)
        usaid_funding_text = font.render(f"U.S.A.I.D Funding: ${game.usaid_funding:,}", True, WHITE)
        cnn_funding_text = font.render(f"CNN Funding: ${game.cnn_funding:,}", True, WHITE)
        quit_text = debt_font.render("Press Q to Quit", True, WHITE)
        god_mode_text = debt_font.render(f"Press G for God Mode: {'ON' if game.god_mode else 'OFF'}", True, WHITE)
        pause_text = debt_font.render("Press P to Pause the Game", True, WHITE)
        screen.blit(debt_text, (WIDTH - debt_text.get_width() - 20, 20))
        screen.blit(debt_per_citizen_text, (WIDTH - debt_per_citizen_text.get_width() - 20, 40))
        screen.blit(debt_per_household_text, (WIDTH - debt_per_household_text.get_width() - 20, 60))
        screen.blit(unfunded_text, (WIDTH - unfunded_text.get_width() - 20, 80))
        screen.blit(score_text, (20, 20))
        screen.blit(lives_text, (20, 60))
        screen.blit(combo_text, (20, 100))
        screen.blit(usaid_funding_text, (20, 140))
        screen.blit(cnn_funding_text, (20, 180))
        screen.blit(quit_text, (20, HEIGHT - 60))
        screen.blit(god_mode_text, (20, HEIGHT - 40))
        screen.blit(pause_text, (20, HEIGHT - 20))

    elif game.game_over:
        if game.game_over_fade_timer > 0 and game.explosion_particles:
            for particle in game.explosion_particles:
                pygame.draw.rect(screen, particle["color"], [int(particle["pos"][0]), int(particle["pos"][1]), 5, 5])
            fade_surface = pygame.Surface((WIDTH, HEIGHT))
            fade_surface.fill(BLACK)
            fade_alpha = int((GAME_OVER_FADE_DURATION - game.game_over_fade_timer) / GAME_OVER_FADE_DURATION * 255)
            fade_surface.set_alpha(fade_alpha)
            screen.blit(fade_surface, (0, 0))
        else:
            for pos in game.death_positions:
                pygame.draw.line(screen, WHITE, 
                                 (pos[0] - 20, pos[1] - 20), 
                                 (pos[0] + 20, pos[1] + 20), 5)
                pygame.draw.line(screen, WHITE, 
                                 (pos[0] + 20, pos[1] - 20), 
                                 (pos[0] - 20, pos[1] + 20), 5)
            game_over_text = large_font.render("Game Over" if game.lives <= 0 else "Victory!", True, RED if game.lives <= 0 else GREEN)
            battle_over_text = headline_font.render(f"This battle may be over Captain {game.player_name}", True, WHITE)
            war_continues_text = headline_font.render("But the War Continues...", True, WHITE)
            score_text = headline_font.render(f"Your Score: {game.score}", True, WHITE)
            asteroid_kills_text = debt_font.render(f"Asteroids Destroyed: {game.asteroid_kills}", True, WHITE)
            cnn_kills_text = debt_font.render(f"CNN UFOs Destroyed: {game.ufo_kills['cnn']}", True, WHITE)
            usaid_kills_text = debt_font.render(f"U.S.A.I.D UFOs Destroyed: {game.ufo_kills['usaid']}", True, WHITE)
            jesus_kills_text = debt_font.render(f"Jesus UFOs Destroyed: {game.ufo_kills['jesus']}", True, WHITE)
            climate_kills_text = debt_font.render(f"Climate Crisis UFOs Destroyed: {game.ufo_kills['climatecrisis']}", True, WHITE)
            orange_man_kills_text = debt_font.render(f"Orange Man Bad UFOs Destroyed: {game.ufo_kills['orangemanbad']}", True, WHITE)
            pharma_kills_text = debt_font.render(f"Pharma UFOs Destroyed: {game.ufo_kills['pharma']}", True, WHITE)
            dei_kills_text = debt_font.render(f"DEI UFOs Destroyed: {game.ufo_kills['dei']}", True, WHITE)
            isis_kills_text = debt_font.render(f"ISIS UFOs Destroyed: {game.ufo_kills['isis']}", True, WHITE)
            usaid_funding_text = debt_font.render(f"U.S.A.I.D Funding Left: ${game.usaid_funding:,}", True, WHITE)
            cnn_funding_text = debt_font.render(f"CNN Funding Left: ${game.cnn_funding:,}", True, WHITE)
            debt_text = debt_font.render(f"U.S. National Debt: ${game.national_debt:,}", True, YELLOW)
            debt_per_citizen_text = debt_font.render(f"Debt per Citizen: ${(game.national_debt / US_POPULATION):,.2f}", True, YELLOW)
            debt_per_household_text = debt_font.render(f"Debt per Household: ${(game.national_debt / US_HOUSEHOLDS):,.2f}", True, YELLOW)
            unfunded_text = debt_font.render(f"Unfunded Liabilities: ${game.unfunded_liabilities:,}", True, YELLOW)
            high_scores_title = headline_font.render("High Scores", True, WHITE)
            high_scores_list = [debt_font.render(f"{name}: {score}", True, WHITE) for name, score in sorted(game.high_scores.items(), key=lambda x: x[1], reverse=True)[:10]]
            restart_text = headline_font.render("N for New Game", True, WHITE)
            restart_text.set_alpha(255 if game.game_over_display_timer <= 0 else 0)
            continue_text = headline_font.render("C to Continue", True, WHITE)
            continue_text.set_alpha(255 if game.game_over_display_timer <= 0 else 0)
            quit_text = headline_font.render("Q to Quit", True, WHITE)
            for text in [restart_text, continue_text, quit_text]:
                if text == restart_text:
                    char = 'N'
                elif text == continue_text:
                    char = 'C'
                else:
                    char = 'Q'
                text_surface = headline_font.render(text.get_text() if hasattr(text, 'get_text') else str(text), True, WHITE)
                for i, c in enumerate(text_surface.get_text() if hasattr(text_surface, 'get_text') else str(text_surface)):
                    if c == char:
                        text_surface.blit(headline_font.render(c, True, YELLOW), (i * headline_font.size(c)[0], 0))

            # Increased spacing below Game Over
            GAME_OVER_TEXT_Y_BASE = HEIGHT // 3  # Adjusted base position
            screen.blit(game_over_text, (WIDTH // 2 - game_over_text.get_width() // 2, GAME_OVER_TEXT_Y_BASE - 100))
            screen.blit(battle_over_text, (WIDTH // 2 - battle_over_text.get_width() // 2, GAME_OVER_TEXT_Y_BASE - 40))
            screen.blit(war_continues_text, (WIDTH // 2 - war_continues_text.get_width() // 2, GAME_OVER_TEXT_Y_BASE))
            y_pos = GAME_OVER_TEXT_Y_BASE + 60
            screen.blit(score_text, (WIDTH // 2 - score_text.get_width() // 2, y_pos))
            screen.blit(asteroid_kills_text, (WIDTH // 2 - asteroid_kills_text.get_width() // 2, y_pos + STATS_SPACING * 2))
            screen.blit(cnn_kills_text, (WIDTH // 2 - cnn_kills_text.get_width() // 2, y_pos + STATS_SPACING * 3))
            screen.blit(usaid_kills_text, (WIDTH // 2 - usaid_kills_text.get_width() // 2, y_pos + STATS_SPACING * 4))
            screen.blit(jesus_kills_text, (WIDTH // 2 - jesus_kills_text.get_width() // 2, y_pos + STATS_SPACING * 5))
            screen.blit(climate_kills_text, (WIDTH // 2 - climate_kills_text.get_width() // 2, y_pos + STATS_SPACING * 6))
            screen.blit(orange_man_kills_text, (WIDTH // 2 - orange_man_kills_text.get_width() // 2, y_pos + STATS_SPACING * 7))
            screen.blit(pharma_kills_text, (WIDTH // 2 - pharma_kills_text.get_width() // 2, y_pos + STATS_SPACING * 8))
            screen.blit(dei_kills_text, (WIDTH // 2 - dei_kills_text.get_width() // 2, y_pos + STATS_SPACING * 9))
            screen.blit(isis_kills_text, (WIDTH // 2 - isis_kills_text.get_width() // 2, y_pos + STATS_SPACING * 10))
            screen.blit(usaid_funding_text, (WIDTH // 2 - usaid_funding_text.get_width() // 2, y_pos + STATS_SPACING * 11))
            screen.blit(cnn_funding_text, (WIDTH // 2 - cnn_funding_text.get_width() // 2, y_pos + STATS_SPACING * 12))
            high_scores_y = y_pos + STATS_SPACING * 13 + STATS_SPACING * 2
            screen.blit(high_scores_title, (WIDTH // 2 - high_scores_title.get_width() // 2, high_scores_y))
            for i, score_line in enumerate(high_scores_list):
                screen.blit(score_line, (WIDTH // 2 - score_line.get_width() // 2, high_scores_y + STATS_SPACING * (i + 2)))
            screen.blit(debt_text, (WIDTH - debt_text.get_width() - 20, 20))
            screen.blit(debt_per_citizen_text, (WIDTH - debt_per_citizen_text.get_width() - 20, 40))
            screen.blit(debt_per_household_text, (WIDTH - debt_per_household_text.get_width() - 20, 60))
            screen.blit(unfunded_text, (WIDTH - unfunded_text.get_width() - 20, 80))
            screen.blit(restart_text, (WIDTH // 2 - restart_text.get_width() // 2, HEIGHT - 180))
            screen.blit(continue_text, (WIDTH // 2 - continue_text.get_width() // 2, HEIGHT - 120))
            screen.blit(quit_text, (WIDTH // 2 - quit_text.get_width() // 2, HEIGHT - 60))
            fade_surface = pygame.Surface((WIDTH, HEIGHT))
            fade_surface.fill(BLACK)
            fade_alpha = int((game.game_over_fade_timer / GAME_OVER_FADE_DURATION) * 255) if game.game_over_fade_timer > 0 else 0
            fade_surface.set_alpha(fade_alpha)
            screen.blit(fade_surface, (0, 0))
    else:
        for particle in game.explosion_particles:
            pygame.draw.rect(screen, particle["color"], [int(particle["pos"][0]), int(particle["pos"][1]), 5, 5])
        for particle in game.thrust_particles:
            pygame.draw.circle(screen, WHITE, [int(particle["pos"][0]), int(particle["pos"][1])], 2)

        if not game.game_over and game.respawn_timer == 0 and game.ship_visible:
            should_draw = (game.invuln_timer == 0) or (game.invuln_timer > 0 and frame_count % 10 < 5)
            if should_draw:
                nose = [game.player_pos[0] + PLAYER_SIZE * math.cos(math.radians(game.player_angle)),
                        game.player_pos[1] - PLAYER_SIZE * math.sin(math.radians(game.player_angle))]
                left_fin = [game.player_pos[0] + PLAYER_SIZE * 0.5 * math.cos(math.radians(game.player_angle + 135)),
                            game.player_pos[1] - PLAYER_SIZE * 0.5 * math.sin(math.radians(game.player_angle + 135))]
                right_fin = [game.player_pos[0] + PLAYER_SIZE * 0.5 * math.cos(math.radians(game.player_angle - 135)),
                             game.player_pos[1] - PLAYER_SIZE * 0.5 * math.sin(math.radians(game.player_angle - 135))]
                left_body = [game.player_pos[0] + PLAYER_SIZE * 0.8 * math.cos(math.radians(game.player_angle + 160)),
                             game.player_pos[1] - PLAYER_SIZE * 0.8 * math.sin(math.radians(game.player_angle + 160))]
                right_body = [game.player_pos[0] + PLAYER_SIZE * 0.8 * math.cos(math.radians(game.player_angle - 160)),
                              game.player_pos[1] - PLAYER_SIZE * 0.8 * math.sin(math.radians(game.player_angle - 160))]
                pygame.draw.polygon(screen, RED, [nose, left_fin, right_fin], 0)
                pygame.draw.polygon(screen, WHITE, [left_fin, left_body, right_body, right_fin], 0)
                pygame.draw.polygon(screen, BLUE, [left_body, right_body, game.player_pos], 0)
        elif game.lives <= 0:
            pygame.draw.circle(screen, WHITE, [int(game.player_pos[0]), int(game.player_pos[1])], 5)

        for bullet in game.bullets:
            pygame.draw.circle(screen, bullet["color"], [int(bullet["pos"][0]), int(bullet["pos"][1])], 5 if game.active_power_up == "bullet_blast" else 3)

        for asteroid in game.asteroids:
            rotated_points = [[asteroid["pos"][0] + x * math.cos(math.radians(asteroid["rotation"])) - y * math.sin(math.radians(asteroid["rotation"])),
                              asteroid["pos"][1] + x * math.sin(math.radians(asteroid["rotation"])) + y * math.cos(math.radians(asteroid["rotation"]))]
                             for x, y in asteroid["points"]]
            pygame.draw.polygon(screen, WHITE, rotated_points, 1)

        if game.saucer:
            x, y = int(game.saucer["pos"][0]), int(game.saucer["pos"][1])
            pygame.draw.circle(screen, WHITE, [x, y], int(SAUCER_SIZE / 2), 1)
            pygame.draw.circle(screen, WHITE, [x, y], int(SAUCER_SIZE / 4), 1)
            text = "U.S.A.I.D" if game.saucer.get("is_dei", False) else "CNN"
            color = RAINBOW_COLORS[game.dei_color_timer // 10 % len(RAINBOW_COLORS)] if game.saucer.get("is_dei", False) else RED
            game.dei_color_timer += 1
            ufo_text = font.render(text, True, color)
            ufo_rect = ufo_text.get_rect(center=(x, y))
            pygame.draw.rect(screen, BLACK, ufo_rect)
            screen.blit(ufo_text, ufo_rect)
        if game.jesus_ufo:
            x, y = int(game.jesus_ufo["pos"][0]), int(game.jesus_ufo["pos"][1])
            pygame.draw.circle(screen, VIOLET, [x, y], int(SAUCER_SIZE / 2), 1)
            ufo_text = font.render("Jesus", True, VIOLET)
            ufo_rect = ufo_text.get_rect(center=(x, y))
            pygame.draw.rect(screen, BLACK, ufo_rect)
            screen.blit(ufo_text, ufo_rect)
        if game.climate_ufo:
            x, y = int(game.climate_ufo["pos"][0]), int(game.climate_ufo["pos"][1])
            pygame.draw.circle(screen, GREEN, [x, y], int(SAUCER_SIZE / 2), 1)
            ufo_text = font.render("Climate Crisis", True, GREEN)
            ufo_rect = ufo_text.get_rect(center=(x, y))
            pygame.draw.rect(screen, BLACK, ufo_rect)
            screen.blit(ufo_text, ufo_rect)
        if game.orange_man_ufo:
            x, y = int(game.orange_man_ufo["pos"][0]), int(game.orange_man_ufo["pos"][1])
            pygame.draw.circle(screen, ORANGE, [x, y], int(SAUCER_SIZE / 2), 1)
            ufo_text = font.render("Orange Man Bad", True, ORANGE)
            ufo_rect = ufo_text.get_rect(center=(x, y))
            pygame.draw.rect(screen, BLACK, ufo_rect)
            screen.blit(ufo_text, ufo_rect)
        if game.pharma_ufo:
            x, y = int(game.pharma_ufo["pos"][0]), int(game.pharma_ufo["pos"][1])
            pygame.draw.circle(screen, BLUE, [x, y], int(SAUCER_SIZE / 2), 1)
            ufo_text = font.render("Pharma", True, BLUE)
            ufo_rect = ufo_text.get_rect(center=(x, y))
            pygame.draw.rect(screen, BLACK, ufo_rect)
            screen.blit(ufo_text, ufo_rect)
        if game.dei_ufo:
            x, y = int(game.dei_ufo["pos"][0]), int(game.dei_ufo["pos"][1])
            pygame.draw.circle(screen, PINK, [x, y], int(SAUCER_SIZE / 2), 1)
            ufo_text = font.render("DEI", True, PINK)
            ufo_rect = ufo_text.get_rect(center=(x, y))
            pygame.draw.rect(screen, BLACK, ufo_rect)
            screen.blit(ufo_text, ufo_rect)
        if game.isis_ufo:
            x, y = int(game.isis_ufo["pos"][0]), int(game.isis_ufo["pos"][1])
            pygame.draw.circle(screen, MAUVE, [x, y], int(SAUCER_SIZE / 2), 1)
            ufo_text = font.render("ISIS", True, MAUVE)
            ufo_rect = ufo_text.get_rect(center=(x, y))
            pygame.draw.rect(screen, BLACK, ufo_rect)
            screen.blit(ufo_text, ufo_rect)

        if game.meme_image and game.meme_pos:
            meme_surface = game.meme_image.copy()
            meme_surface.set_alpha(game.meme_alpha)
            meme_rect = meme_surface.get_rect(center=game.meme_pos)
            border_surface = pygame.Surface((meme_rect.width + 4, meme_rect.height + 4), pygame.SRCALPHA)
            pygame.draw.rect(border_surface, WHITE, border_surface.get_rect(), 2)
            # Pulse every 2 seconds (120 frames at 60 FPS)
            if game.in_safe_space and frame_count % 120 < 60:
                border_surface.set_alpha(255)
            else:
                border_surface.set_alpha(game.meme_alpha)
            screen.blit(border_surface, (meme_rect.left - 2, meme_rect.top - 2))
            if game.in_safe_space:
                top_text = font.render("YOU ARE IN A", True, WHITE)
                bottom_text = font.render("SAFE SPACE", True, WHITE)
                top_text.set_alpha(game.meme_alpha)
                bottom_text.set_alpha(game.meme_alpha)
                # Match spacing: 10px above/below border
                screen.blit(top_text, (meme_rect.centerx - top_text.get_width() // 2, meme_rect.top - top_text.get_height() - 10))
                screen.blit(bottom_text, (meme_rect.centerx - bottom_text.get_width() // 2, meme_rect.bottom + 10))
            else:
                safe_text = font.render("SAFE", True, WHITE)
                space_text = font.render("SPACE", True, WHITE)
                safe_text.set_alpha(game.meme_alpha)
                space_text.set_alpha(game.meme_alpha)
                screen.blit(safe_text, (meme_rect.centerx - safe_text.get_width() // 2, meme_rect.top - safe_text.get_height() - 10))
                screen.blit(space_text, (meme_rect.centerx - space_text.get_width() // 2, meme_rect.bottom + 10))
            screen.blit(meme_surface, meme_rect)

        debt_text = debt_font.render(f"U.S. National Debt: ${game.national_debt:,}", True, YELLOW)
        debt_per_citizen_text = debt_font.render(f"Debt per Citizen: ${(game.national_debt / US_POPULATION):,.2f}", True, YELLOW)
        debt_per_household_text = debt_font.render(f"Debt per Household: ${(game.national_debt / US_HOUSEHOLDS):,.2f}", True, YELLOW)
        unfunded_text = debt_font.render(f"Unfunded Liabilities: ${game.unfunded_liabilities:,}", True, YELLOW)
        score_text = font.render(f"Score: {game.score}", True, WHITE)
        lives_text = font.render(f"Lives: {'Infinite' if game.god_mode else game.lives}", True, WHITE)
        combo_text = font.render(f"Combo: x{game.combo_count}", True, WHITE)
        usaid_funding_text = font.render(f"U.S.A.I.D Funding: ${game.usaid_funding:,}", True, WHITE)
        cnn_funding_text = font.render(f"CNN Funding: ${game.cnn_funding:,}", True, WHITE)
        quit_text = debt_font.render("Press Q to Quit", True, WHITE)
        god_mode_text = debt_font.render(f"Press G for God Mode: {'ON' if game.god_mode else 'OFF'}", True, WHITE)
        pause_text = debt_font.render("Press P to Pause the Game", True, WHITE)

        screen.blit(debt_text, (WIDTH - debt_text.get_width() - 20, 20))
        screen.blit(debt_per_citizen_text, (WIDTH - debt_per_citizen_text.get_width() - 20, 40))
        screen.blit(debt_per_household_text, (WIDTH - debt_per_household_text.get_width() - 20, 60))
        screen.blit(unfunded_text, (WIDTH - unfunded_text.get_width() - 20, 80))
        screen.blit(score_text, (20, 20))
        screen.blit(lives_text, (20, 60))
        screen.blit(combo_text, (20, 100))
        screen.blit(usaid_funding_text, (20, 140))
        screen.blit(cnn_funding_text, (20, 180))
        screen.blit(quit_text, (20, HEIGHT - 60))
        screen.blit(god_mode_text, (20, HEIGHT - 40))
        screen.blit(pause_text, (20, HEIGHT - 20))

        if game.paused:
            fade_surface = pygame.Surface((WIDTH, HEIGHT))
            fade_surface.fill(BLACK)
            fade_surface.set_alpha(128)
            screen.blit(fade_surface, (0, 0))

    pygame.display.flip()