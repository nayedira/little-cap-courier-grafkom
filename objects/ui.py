import pygame
from OpenGL.GL import *

# ==================================
# TEXT
# ==================================

def draw_text(
    text,
    x,
    y,
    font_size=22,
    color=(60, 65, 75),
    align="center"
):
    font = pygame.font.SysFont("Arial", font_size, bold=True)
    text_surface = font.render(text, True, color)

    text_data = pygame.image.tostring(
        text_surface, "RGBA", True
    )

    width, height = text_surface.get_size()

    # Automatic horizontal alignment
    world_width = width / 300
    world_height = height / 300

    if align == "center":
        x -= world_width / 2
    elif align == "right":
        x -= world_width

    texture_id = glGenTextures(1)
    glBindTexture(GL_TEXTURE_2D, texture_id)

    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_LINEAR)
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_LINEAR)

    glTexImage2D(
        GL_TEXTURE_2D, 0, GL_RGBA,
        width, height, 0,
        GL_RGBA, GL_UNSIGNED_BYTE, text_data
    )

    glEnable(GL_TEXTURE_2D)
    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)

    glColor4f(1, 1, 1, 1)

    glBegin(GL_QUADS)

    glTexCoord2f(0, 0)
    glVertex2f(x, y)

    glTexCoord2f(1, 0)
    glVertex2f(x + world_width, y)

    glTexCoord2f(1, 1)
    glVertex2f(x + world_width, y + world_height)

    glTexCoord2f(0, 1)
    glVertex2f(x, y + world_height)

    glEnd()

    glDisable(GL_BLEND)
    glDisable(GL_TEXTURE_2D)

    glDeleteTextures([texture_id])


# ==================================
# PANEL
# ==================================

def draw_panel(x, y, width, height, color):
    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)

    glColor4f(*color)

    glBegin(GL_QUADS)
    glVertex2f(x, y)
    glVertex2f(x + width, y)
    glVertex2f(x + width, y + height)
    glVertex2f(x, y + height)
    glEnd()

    glDisable(GL_BLEND)


# ==================================
# HUD
# ==================================

def draw_hud(
    score,
    has_letter,
    delivery_complete,
    delivered_count=0,
    total_letters=3,
    message="",
    remaining_time=90
):
    draw_panel(
        -1.75, 0.78,
        3.50, 0.17,
        (1.0, 1.0, 1.0, 0.88)
    )

    # Game title
    draw_text(
        "LITTLE CAP COURIER",
        -1.45, 0.83,
        17,
        (100, 90, 120),
        align="left"
    )

    # Score and timer
    draw_text(
        "SCORE: " + str(score),
        1.65, 0.83,
        17,
        (90, 120, 100),
        align="right"
    )

    draw_text(
        "TIME: " + str(max(0, int(remaining_time))),
        0.55, 0.83,
        17,
        (190, 110, 100)
    )

    draw_text(
        "MAIL: " + str(delivered_count) + "/" + str(total_letters),
        -1.65, 0.68,
        15,
        (100, 110, 145),
        align="left"
    )

    if delivery_complete:
        status = "ALL MAIL DELIVERED!"
        status_color = (60, 145, 90)

    elif has_letter:
        status = "FIND THE CORRECT MAILBOX - PRESS SPACE"
        status_color = (190, 125, 65)

    else:
        status = "FIND YOUR NEXT LETTER"
        status_color = (100, 110, 145)

    draw_text(
        status,
        0, 0.68,
        15,
        status_color
    )

    if message:
        draw_text(
            message,
            0, -0.88,
            16,
            (120, 90, 110)
        )


# ==================================
# MAIN MENU
# ==================================

def draw_menu_screen():
    draw_panel(
        -0.90, -0.65,
        1.80, 1.35,
        (1.0, 0.94, 0.83, 0.96)
    )

    draw_text(
        "LITTLE CAP COURIER",
        0, 0.40,
        34,
        (110, 105, 135)
    )

    draw_text(
        "Momo's Little Delivery Adventure",
        0, 0.17,
        17,
        (130, 120, 125)
    )

    draw_text(
        "PRESS ENTER TO PLAY",
        0, -0.10,
        22,
        (80, 145, 110)
    )

    draw_text(
        "A/D - MOVE     W - JUMP",
        0, -0.29,
        15,
        (110, 115, 130)
    )

    draw_text(
        "SPACE - DELIVER",
        0, -0.40,
        15,
        (110, 115, 130)
    )

    draw_text(
        "PRESS ESC TO EXIT",
        0, -0.53,
        15,
        (175, 110, 120)
    )


# ==================================
# PAUSE
# ==================================

def draw_pause_screen():
    draw_panel(
        -0.80, -0.60,
        1.60, 1.20,
        (0.96, 0.93, 0.85, 0.96)
    )

    draw_text(
        "GAME PAUSED",
        0, 0.28,
        32,
        (110, 105, 135)
    )

    draw_text(
        "ESC - RESUME",
        0, 0.02,
        20,
        (70, 140, 110)
    )

    draw_text(
        "R - RESTART",
        0, -0.17,
        20,
        (120, 120, 155)
    )

    draw_text(
        "M - MAIN MENU",
        0, -0.36,
        20,
        (180, 110, 120)
    )


# ==================================
# GAME OVER
# ==================================

def draw_game_over_screen(score):
    draw_panel(
        -0.85, -0.62,
        1.70, 1.24,
        (1.0, 0.88, 0.84, 0.97)
    )

    draw_text(
        "TIME'S UP!",
        0, 0.30,
        36,
        (185, 90, 100)
    )

    draw_text(
        "Momo ran out of time!",
        0, 0.06,
        18,
        (120, 105, 115)
    )

    draw_text(
        "FINAL SCORE: " + str(score),
        0, -0.13,
        19,
        (100, 125, 110)
    )

    draw_text(
        "R - TRY AGAIN",
        0, -0.34,
        18,
        (80, 145, 110)
    )

    draw_text(
        "M - MAIN MENU",
        0, -0.49,
        17,
        (180, 110, 120)
    )


# ==================================
# LEVEL COMPLETE
# ==================================

def draw_win_screen(score=300, delivered_count=3):
    draw_panel(
        -0.90, -0.65,
        1.80, 1.30,
        (1.0, 0.93, 0.78, 0.97)
    )

    draw_text(
        "DELIVERY COMPLETE!",
        0, 0.35,
        29,
        (90, 130, 100)
    )

    draw_text(
        "Momo delivered all the letters!",
        0, 0.10,
        17,
        (100, 100, 110)
    )

    draw_text(
        "MAIL: " + str(delivered_count) + "/3",
        0, -0.10,
        19,
        (100, 130, 110)
    )

    draw_text(
        "FINAL SCORE: " + str(score),
        0, -0.27,
        19,
        (100, 130, 110)
    )

    draw_text(
        "R - PLAY AGAIN",
        0, -0.46,
        17,
        (180, 110, 120)
    )

    draw_text(
        "M - MAIN MENU",
        0, -0.57,
        16,
        (120, 110, 135)
    )
