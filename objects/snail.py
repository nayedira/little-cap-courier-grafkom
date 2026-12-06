from OpenGL.GL import *
import math

# ==============================
# BASIC SHAPES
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

# ==============================
# M O M O
# ==============================

def draw_snail(antenna_sway=0, blink=False):

    # --------------------------
    # SHADOW
    # --------------------------

    draw_oval(
        -0.03, -0.625,
        0.43, 0.035,
        (0.48, 0.67, 0.50)
    )

    # --------------------------
    # BODY
    # --------------------------

    # Badan utama
    draw_oval(
        -0.05, -0.48,
        0.48, 0.16,
        (0.55, 0.82, 0.68)
    )

    # Highlight badan
    draw_oval(
        0.05, -0.43,
        0.24, 0.055,
        (0.69, 0.90, 0.77)
    )

    # Leher dan kepala
    draw_oval(
        0.25, -0.16,
        0.18, 0.38,
        (0.55, 0.82, 0.68)
    )

    # Highlight kepala
    draw_oval(
        0.30, -0.10,
        0.075, 0.20,
        (0.69, 0.90, 0.77)
    )

    # --------------------------
    # SHELL
    # --------------------------

    # Bayangan cangkang
    draw_circle(
        -0.18, -0.135,
        0.325,
        (0.82, 0.47, 0.57)
    )

    # Cangkang utama
    draw_circle(
        -0.18, -0.12,
        0.31,
        (0.96, 0.65, 0.70)
    )

    # Highlight cangkang
    draw_oval(
        -0.27, 0.02,
        0.12, 0.045,
        (1.0, 0.79, 0.81)
    )

    # Spiral cangkang
    glColor3f(0.75, 0.38, 0.48)
    glLineWidth(4)

    glBegin(GL_LINE_STRIP)

    for i in range(101):

        angle = i * 0.12
        radius = 0.015 + i * 0.0017

        x = -0.18 + radius * math.cos(angle)
        y = -0.12 + radius * math.sin(angle)

        glVertex2f(x, y)

    glEnd()

    # --------------------------
    # ANTENNA
    # --------------------------

    glColor3f(0.35, 0.60, 0.48)
    glLineWidth(5)

    glBegin(GL_LINES)

    glVertex2f(0.17, 0.05)
    glVertex2f(0.12 + antenna_sway, 0.25)

    glVertex2f(0.31, 0.05)
    glVertex2f(0.36 + antenna_sway, 0.25)

    glEnd()

    # Ujung antena
    draw_circle(
        0.12 + antenna_sway,
        0.25,
        0.055,
        (0.55, 0.82, 0.68)
    )

    draw_circle(
        0.36 + antenna_sway,
        0.25,
        0.055,
        (0.55, 0.82, 0.68)
    )

    # --------------------------
    # EYES
    # --------------------------
    if blink:

        draw_oval(
            0.12, 0.27,
            0.055, 0.009,
            (0.15, 0.15, 0.20)
        )

        draw_oval(
            0.36, 0.27,
            0.055, 0.009,
            (0.15, 0.15, 0.20)
        )

    else:

        draw_circle(0.12, 0.27, 0.055, (1, 1, 1))
        draw_circle(0.36, 0.27, 0.055, (1, 1, 1))

        draw_circle(0.13, 0.27, 0.027, (0.15, 0.15, 0.20))
        draw_circle(0.37, 0.27, 0.027, (0.15, 0.15, 0.20))

        # Kilauan mata
        draw_circle(0.14, 0.285, 0.010, (1, 1, 1))
        draw_circle(0.38, 0.285, 0.010, (1, 1, 1))

    # --------------------------
    # SMILE
    # --------------------------
    glColor3f(0.25, 0.40, 0.32)
    glLineWidth(2.5)

    glBegin(GL_LINE_STRIP)

    glVertex2f(0.25, -0.10)
    glVertex2f(0.28, -0.13)
    glVertex2f(0.32, -0.14)
    glVertex2f(0.36, -0.13)
    glVertex2f(0.38, -0.10)

    glEnd()

    # --------------------------
    # BLUSH
    # --------------------------
    draw_circle(
        0.19, -0.05,
        0.045,
        (1.0, 0.65, 0.68)
    )

    draw_circle(
        0.40, -0.05,
        0.045,
        (1.0, 0.65, 0.68)
    )
