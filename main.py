# Little cap courier 
# Inaaya Azeen Nadira
# 140810240024

import math
import pygame

from OpenGL.GL import *

from objects.snail import draw_snail
from objects.environment import draw_environment
from objects.letter import draw_letter, draw_carried_letter
from objects.destination import draw_destination

from objects.ui import (
    draw_hud,
    draw_win_screen,
    draw_menu_screen,
    draw_pause_screen,
    draw_game_over_screen
)

from objects.effects import (
    spawn_particles,
    update_particles,
    draw_particles
)


# ==============================
# INITIALIZATION
# ==============================
pygame.init()

display = (1100, 600)

pygame.display.set_mode(
    display,
    pygame.DOUBLEBUF | pygame.OPENGL
)

glViewport(0, 0, 1100, 600)

glMatrixMode(GL_PROJECTION)
glLoadIdentity()
glOrtho(-1.833, 1.833, -1, 1, -1, 1)

glMatrixMode(GL_MODELVIEW)
glLoadIdentity()

pygame.display.set_caption("Little Cap Courier")

glClearColor(0.75, 0.85, 0.95, 1.0)

clock = pygame.time.Clock()
running = True

# ==============================
# GAME SETTINGS
# ==============================

GAME_TIME = 90

snail_speed = 0.75
start_x = 0.0

letter_positions = [-1.45, -0.10, 1.25]

house_positions = [-1.15, 0.0, 1.15]

mailbox_positions = [
    x - 0.22 for x in house_positions
]

letter_targets = [2, 0, 1]

house_colors = [
    ((1.0, 0.78, 0.65), (0.85, 0.43, 0.48)),
    ((0.75, 0.88, 0.75), (0.42, 0.68, 0.52)),
    ((0.78, 0.82, 1.0), (0.48, 0.52, 0.82))
]

total_letters = 3

# ==============================
# OBSTACLES
# ==============================

puddle_positions = [-0.78, 0.55]
rock_positions = [-0.40, 1.55]

jump_height = 0.0
jump_velocity = 0.0
is_jumping = False

gravity = 3.5
jump_power = 1.35

puddle_cooldown = 0.0
rock_cooldown = 0.0

slow_timer = 0.0

# ==============================
# GAME VARIABLES
# ==============================

game_state = "menu"

snail_x = start_x

animation_time = 0

delivered_count = 0

has_letter = False
delivery_complete = False

score = 0
remaining_time = GAME_TIME
game_message = "Find the first letter!"
bob_height = 0

# ==============================
# RESET GAME
# ==============================

def reset_game():

    global snail_x
    global animation_time
    global delivered_count
    global has_letter
    global delivery_complete
    global score
    global remaining_time
    global game_message
    global bob_height
    global jump_height
    global jump_velocity
    global is_jumping
    global puddle_cooldown
    global rock_cooldown
    global slow_timer

    snail_x = start_x

    animation_time = 0

    delivered_count = 0

    has_letter = False
    delivery_complete = False

    score = 0

    remaining_time = GAME_TIME

    game_message = "Find the first letter!"

    bob_height = 0
    jump_height = 0.0
    jump_velocity = 0.0
    is_jumping = False

    puddle_cooldown = 0.0
    rock_cooldown = 0.0
    slow_timer = 0.0

    from objects.effects import particles
    particles.clear()

# ==============================
# RETURN TO MENU
# ==============================

def return_to_menu():

    global game_state

    reset_game()
    game_state = "menu"

# ==============================
# DRAW OBSTACLES
# ==============================

def draw_puddle(x):
    # Genangan air
    glColor3f(0.48, 0.72, 0.82)

    glBegin(GL_TRIANGLE_FAN)
    glVertex2f(x, -0.77)

    for angle in range(0, 361, 10):
        rad = math.radians(angle)

        glVertex2f(
            x + math.cos(rad) * 0.105,
            -0.77 + math.sin(rad) * 0.035
        )

    glEnd()

    # Kilauan air
    glColor3f(0.85, 0.96, 0.98)

    glBegin(GL_LINES)
    glVertex2f(x - 0.045, -0.765)
    glVertex2f(x - 0.015, -0.765)

    glVertex2f(x + 0.025, -0.78)
    glVertex2f(x + 0.055, -0.78)
    glEnd()

def draw_rock(x):
    # Batu
    glColor3f(0.55, 0.52, 0.56)

    glBegin(GL_TRIANGLE_FAN)

    glVertex2f(x, -0.735)

    glVertex2f(x - 0.075, -0.79)
    glVertex2f(x - 0.065, -0.735)
    glVertex2f(x - 0.025, -0.69)
    glVertex2f(x + 0.035, -0.70)
    glVertex2f(x + 0.075, -0.76)
    glVertex2f(x + 0.065, -0.79)

    glEnd()

    # Highlight batu
    glColor3f(0.75, 0.72, 0.76)

    glBegin(GL_LINES)
    glVertex2f(x - 0.025, -0.715)
    glVertex2f(x + 0.005, -0.705)
    glEnd()

# ==============================
# MAIN GAME LOOP
# ==============================

while running:

    delta_time = min(clock.tick(60) / 1000, 0.05)

    move_direction = 0

    # ==========================
    # EVENT HANDLING
    # ==========================

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            # ------------------
            # MAIN MENU
            # ------------------

            if game_state == "menu":

                if event.key == pygame.K_RETURN:

                    reset_game()
                    game_state = "playing"

                elif event.key == pygame.K_ESCAPE:

                    running = False

            # ------------------
            # GAMEPLAY
            # ------------------

            elif game_state == "playing":

                if event.key == pygame.K_ESCAPE:

                    game_state = "paused"

                elif event.key == pygame.K_r:

                    reset_game()
                
                elif event.key in (pygame.K_w, pygame.K_UP):

                    if not is_jumping:

                        is_jumping = True
                        jump_velocity = jump_power


                elif event.key == pygame.K_SPACE:

                    if has_letter and not delivery_complete:

                        nearest_mailbox = None
                        nearest_distance = 999

                        for i, mailbox_x in enumerate(mailbox_positions):

                            distance = abs(snail_x - mailbox_x)

                            if distance < nearest_distance:

                                nearest_distance = distance
                                nearest_mailbox = i

                        if nearest_distance < 0.15:

                            correct_target = letter_targets[delivered_count]

                            if nearest_mailbox == correct_target:

                                has_letter = False

                                score += 100

                                delivered_count += 1

                                spawn_particles(
                                    mailbox_positions[nearest_mailbox],
                                    -0.45,
                                    amount=55,
                                    style="win"
                                )

                                if delivered_count == total_letters:

                                    delivery_complete = True
                                    game_state = "win"

                                    game_message = "All letters delivered!"

                                else:

                                    game_message = "Great job! Find the next letter!"

                            else:

                                game_message = "Wrong mailbox! Try another one!"

                        else:

                            game_message = "Move closer to a mailbox!"

            # ------------------
            # PAUSE
            # ------------------

            elif game_state == "paused":

                if event.key == pygame.K_ESCAPE:

                    game_state = "playing"

                elif event.key == pygame.K_r:

                    reset_game()
                    game_state = "playing"

                elif event.key == pygame.K_m:

                    return_to_menu()

            # ------------------
            # GAME OVER
            # ------------------

            elif game_state == "game_over":

                if event.key == pygame.K_r:

                    reset_game()
                    game_state = "playing"

                elif event.key == pygame.K_m:

                    return_to_menu()

                elif event.key == pygame.K_ESCAPE:

                    return_to_menu()

            # ------------------
            # LEVEL COMPLETE
            # ------------------

            elif game_state == "win":

                if event.key == pygame.K_r:

                    reset_game()
                    game_state = "playing"

                elif event.key == pygame.K_m:

                    return_to_menu()

                elif event.key == pygame.K_ESCAPE:

                    return_to_menu()

    # ==========================
    # GAMEPLAY UPDATE
    # ==========================

    if game_state == "playing":

        animation_time += delta_time

        remaining_time -= delta_time

        update_particles(delta_time)

        # ------------------
        # TIMER
        # ------------------

        if remaining_time <= 0:

            remaining_time = 0

            game_state = "game_over"

        # ------------------
        # MOVEMENT
        # ------------------

        if game_state == "playing":

            keys = pygame.key.get_pressed()

            if keys[pygame.K_RIGHT] or keys[pygame.K_d]:

                move_direction += 1

            if keys[pygame.K_LEFT] or keys[pygame.K_a]:

                move_direction -= 1

            current_speed = snail_speed

            if slow_timer > 0:
                current_speed *= 0.45

            snail_x += (
                move_direction
                * current_speed
                * delta_time
            )

            snail_x = max(-1.65, min(1.65, snail_x))
        
            # ------------------
            # JUMP PHYSICS
            # ------------------

            if is_jumping:

                jump_height += jump_velocity * delta_time

                jump_velocity -= gravity * delta_time

                if jump_height <= 0:

                    jump_height = 0
                    jump_velocity = 0
                    is_jumping = False

            # ------------------
            # OBSTACLE COOLDOWNS
            # ------------------

            puddle_cooldown = max(
                0,
                puddle_cooldown - delta_time
            )

            rock_cooldown = max(
                0,
                rock_cooldown - delta_time
            )

            slow_timer = max(
                0,
                slow_timer - delta_time
            )

            # ------------------
            # PUDDLE COLLISION
            # ------------------

            for puddle_x in puddle_positions:

                distance = abs(snail_x - puddle_x)

                if distance < 0.12 and puddle_cooldown == 0:

                    if jump_height < 0.13:

                        remaining_time = max(
                            0,
                            remaining_time - 5
                        )

                        game_message = "Splash! Lost 5 seconds!"

                        puddle_cooldown = 1.5

                        spawn_particles(
                            puddle_x,
                            -0.70,
                            amount=12,
                            style="pickup"
                        )

                    else:

                        puddle_cooldown = 0.5
                        game_message = "Nice jump!"

            # ------------------
            # ROCK COLLISION
            # ------------------

            for rock_x in rock_positions:

                distance = abs(snail_x - rock_x)

                if distance < 0.11 and rock_cooldown == 0:

                    slow_timer = 1.2
                    rock_cooldown = 1.5

                    game_message = "Ouch! Momo slowed down!"

        # ------------------
        # LETTER PICKUP
        # ------------------

        if (
            not has_letter
            and not delivery_complete
            and game_state == "playing"
        ):

            current_letter_x = letter_positions[delivered_count]

            distance_to_letter = abs(
                snail_x - current_letter_x
            )

            if distance_to_letter < 0.12:

                has_letter = True

                game_message = "Find the correct mailbox!"

                spawn_particles(
                    current_letter_x,
                    -0.48,
                    amount=20,
                    style="pickup"
                )

    # ==========================
    # ANIMATION
    # ==========================

    if game_state in ("playing", "win"):

        if move_direction != 0:

            bob_height = math.sin(
                animation_time * 12
            ) * 0.018

        else:

            bob_height = math.sin(
                animation_time * 2.5
            ) * 0.006

        antenna_sway = (
            math.sin(animation_time * 3) * 0.025
        )

        blink = animation_time % 4 < 0.15

        cloud_offset = (
            math.sin(animation_time * 0.3) * 0.08
        )

    else:

        antenna_sway = 0
        blink = False
        cloud_offset = 0

    # ==========================
    # DRAWING
    # ==========================

    glClear(GL_COLOR_BUFFER_BIT)

    # Background
    draw_environment(cloud_offset)
    
    # --------------------------
    # DRAW OBSTACLES
    # --------------------------

    for puddle_x in puddle_positions:
        draw_puddle(puddle_x)

    for rock_x in rock_positions:
        draw_rock(rock_x)


    # --------------------------
    # HOUSES
    # --------------------------

    for i in range(total_letters):

        wall_color, roof_color = house_colors[i]

        draw_destination(
            house_positions[i],
            wall_color,
            roof_color,
            delivered=(i in letter_targets[:delivered_count])
        )

    # --------------------------
    # LOOSE LETTER
    # --------------------------

    if (
        game_state in ("playing", "paused")
        and not has_letter
        and not delivery_complete
    ):

        current_letter_x = letter_positions[delivered_count]

        current_target = letter_targets[delivered_count]

        letter_color = house_colors[current_target][0]

        letter_bob = math.sin(
            animation_time * 3
        ) * 0.025

        draw_letter(
            current_letter_x,
            -0.61 + letter_bob,
            0.85,
            letter_color
        )

    # --------------------------
    # SNAIL
    # --------------------------

    glPushMatrix()

    glTranslatef(
        snail_x,
        bob_height + jump_height,
        0
    )

    glTranslatef(0, -0.64, 0)
    glScalef(0.60, 0.60, 1)
    glTranslatef(0, 0.64, 0)

    draw_snail(
        antenna_sway=antenna_sway,
        blink=blink
    )

    if has_letter:

        current_target = letter_targets[delivered_count]

        letter_color = house_colors[current_target][0]

        draw_carried_letter(letter_color)

    glPopMatrix()

    # --------------------------
    # PARTICLES
    # --------------------------

    draw_particles()

    # ==========================
    # UI STATES
    # ==========================

    if game_state in ("playing", "paused", "win", "game_over"):

        draw_hud(
            score,
            has_letter,
            delivery_complete,
            delivered_count,
            total_letters,
            game_message,
            remaining_time
        )

    if game_state == "menu":

        draw_menu_screen()

    elif game_state == "paused":

        draw_pause_screen()

    elif game_state == "game_over":

        draw_game_over_screen(score)

    elif game_state == "win":

        draw_win_screen(score, delivered_count)

    pygame.display.flip()


# ==============================
# EXIT
# ==============================

pygame.quit()
