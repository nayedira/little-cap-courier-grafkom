from OpenGL.GL import *
import math


# ==============================
# FUNGSI DASAR
# ==============================

def draw_circle(x, y, radius, color):
    glColor3f(*color)

    glBegin(GL_TRIANGLE_FAN)
    glVertex2f(x, y)

    for i in range(101):
        angle = 2 * math.pi * i / 100

        glVertex2f(
            x + radius * math.cos(angle),
            y + radius * math.sin(angle)
        )

    glEnd()


def draw_oval(x, y, rx, ry, color):
    glColor3f(*color)

    glBegin(GL_TRIANGLE_FAN)
    glVertex2f(x, y)

    for i in range(101):
        angle = 2 * math.pi * i / 100

        glVertex2f(
            x + rx * math.cos(angle),
            y + ry * math.sin(angle)
        )

    glEnd()


def draw_rectangle(x, y, width, height, color):
    glColor3f(*color)

    glBegin(GL_QUADS)

    glVertex2f(x, y)
    glVertex2f(x + width, y)
    glVertex2f(x + width, y + height)
    glVertex2f(x, y + height)

    glEnd()


# ==============================
# AWAN
# ==============================

def draw_cloud(x, y, scale=1):
    cloud_color = (0.96, 0.97, 1.0)

    draw_oval(
        x, y,
        0.13 * scale,
        0.07 * scale,
        cloud_color
    )

    draw_circle(
        x - 0.08 * scale,
        y + 0.035 * scale,
        0.07 * scale,
        cloud_color
    )

    draw_circle(
        x,
        y + 0.07 * scale,
        0.09 * scale,
        cloud_color
    )

    draw_circle(
        x + 0.09 * scale,
        y + 0.025 * scale,
        0.065 * scale,
        cloud_color
    )


# ==============================
# JAMUR
# ==============================

def draw_mushroom(x, y, scale, cap_color):

    # Batang jamur
    draw_oval(
        x, y + 0.09 * scale,
        0.055 * scale,
        0.12 * scale,
        (0.96, 0.88, 0.76)
    )

    # Tudung jamur
    glColor3f(*cap_color)

    glBegin(GL_TRIANGLE_FAN)

    glVertex2f(x, y + 0.18 * scale)

    for i in range(101):
        angle = math.pi * i / 100

        glVertex2f(
            x + 0.15 * scale * math.cos(angle),
            y + 0.18 * scale
            + 0.12 * scale * math.sin(angle)
        )

    glEnd()

    # Bintik jamur
    spot_color = (1.0, 0.95, 0.88)

    draw_circle(
        x - 0.06 * scale,
        y + 0.23 * scale,
        0.018 * scale,
        spot_color
    )

    draw_circle(
        x + 0.055 * scale,
        y + 0.25 * scale,
        0.022 * scale,
        spot_color
    )


# ==============================
# BUNGA
# ==============================

def draw_flower(x, y, scale=1):

    petal_color = (1.0, 0.72, 0.78)

    # Kelopak
    draw_circle(x - 0.025 * scale, y, 0.035 * scale, petal_color)
    draw_circle(x + 0.025 * scale, y, 0.035 * scale, petal_color)
    draw_circle(x, y + 0.025 * scale, 0.035 * scale, petal_color)
    draw_circle(x, y - 0.025 * scale, 0.035 * scale, petal_color)

    # Bagian tengah
    draw_circle(
        x, y,
        0.022 * scale,
        (1.0, 0.82, 0.38)
    )

    # Batang
    glColor3f(0.30, 0.58, 0.38)
    glLineWidth(2)

    glBegin(GL_LINES)
    glVertex2f(x, y - 0.04 * scale)
    glVertex2f(x, y - 0.14 * scale)
    glEnd()


# ==============================
# LINGKUNGAN GAME
# ==============================


def draw_environment(cloud_offset=0):

    # ==============================
    # BACKGROUND HILLS
    # ==============================

    draw_oval(
        -1.25, -0.48,
        0.95, 0.40,
        (0.68, 0.82, 0.72)
    )

    draw_oval(
        1.20, -0.47,
        1.05, 0.42,
        (0.68, 0.82, 0.72)
    )

    # ==============================
    # MAIN GROUND
    # ==============================

    draw_rectangle(
        -1.833, -1.0,
        3.666, 0.36,
        (0.64, 0.80, 0.57)
    )

    # Rumput bagian depan
    draw_oval(
        -1.10, -0.68,
        1.00, 0.16,
        (0.69, 0.85, 0.61)
    )

    draw_oval(
        0.0, -0.69,
        1.00, 0.15,
        (0.69, 0.85, 0.61)
    )

    draw_oval(
        1.10, -0.68,
        1.00, 0.16,
        (0.69, 0.85, 0.61)
    )

    # ==============================
    # WIDE DIRT PATH
    # ==============================

    draw_oval(
        0.0, -0.91,
        1.95, 0.105,
        (0.84, 0.70, 0.56)
    )

    # ==============================
    # CLOUDS
    # ==============================

    draw_cloud(
        -1.30 + cloud_offset,
        0.72,
        0.90
    )

    draw_cloud(
        0.15 + cloud_offset * 0.7,
        0.84,
        0.65
    )

    draw_cloud(
        1.35 + cloud_offset,
        0.72,
        0.85
    )

    # ==============================
    # DECORATIVE MUSHROOMS
    # ==============================

    draw_mushroom(
        -1.68, -0.72,
        0.70,
        (0.95, 0.48, 0.60)
    )

    draw_mushroom(
        1.68, -0.72,
        0.70,
        (0.72, 0.57, 0.88)
    )

    # Jamur kecil
    draw_mushroom(
        -1.35, -0.83,
        0.40,
        (0.96, 0.69, 0.40)
    )

    draw_mushroom(
        1.35, -0.83,
        0.40,
        (0.96, 0.69, 0.40)
    )

    # ==============================
    # FLOWERS
    # ==============================

    draw_flower(-1.48, -0.58, 0.75)
    draw_flower(-0.95, -0.83, 0.55)

    draw_flower(0.95, -0.83, 0.55)
    draw_flower(1.48, -0.58, 0.75)

