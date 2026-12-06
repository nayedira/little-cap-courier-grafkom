from OpenGL.GL import *

# ==============================
# BASIC SHAPE
# ==============================

def draw_rectangle(x, y, width, height, color):

    glColor3f(*color)

    glBegin(GL_QUADS)

    glVertex2f(x, y)
    glVertex2f(x + width, y)
    glVertex2f(x + width, y + height)
    glVertex2f(x, y + height)

    glEnd()


# ==============================
# HOUSE
# ==============================

def draw_destination(x, wall_color, roof_color, delivered=False):

    # --------------------------
    # HOUSE SHADOW
    # --------------------------

    draw_rectangle(
        x - 0.25, -0.605,
        0.50, 0.035,
        (0.52, 0.68, 0.53)
    )

    # --------------------------
    # HOUSE WALL
    # --------------------------

    draw_rectangle(
        x - 0.19, -0.58,
        0.38, 0.34,
        wall_color
    )

    # Sisi terang rumah
    draw_rectangle(
        x - 0.19, -0.58,
        0.035, 0.34,
        tuple(min(c * 1.10, 1.0) for c in wall_color)
    )

    # --------------------------
    # ROOF
    # --------------------------

    glColor3f(*roof_color)

    glBegin(GL_TRIANGLES)

    glVertex2f(x - 0.26, -0.24)
    glVertex2f(x + 0.26, -0.24)
    glVertex2f(x, 0.04)

    glEnd()

    # Garis bawah atap
    glColor3f(
        roof_color[0] * 0.75,
        roof_color[1] * 0.75,
        roof_color[2] * 0.75
    )

    glLineWidth(3)

    glBegin(GL_LINES)

    glVertex2f(x - 0.25, -0.24)
    glVertex2f(x + 0.25, -0.24)

    glEnd()

    # --------------------------
    # DOOR
    # --------------------------

    draw_rectangle(
        x - 0.055, -0.58,
        0.11, 0.19,
        (0.55, 0.36, 0.32)
    )

    # Gagang pintu
    draw_rectangle(
        x + 0.025, -0.49,
        0.012, 0.012,
        (1.0, 0.82, 0.48)
    )

    # --------------------------
    # WINDOWS
    # --------------------------

    for window_x in [x - 0.155, x + 0.075]:

        draw_rectangle(
            window_x, -0.40,
            0.075, 0.075,
            (0.40, 0.64, 0.72)
        )

        draw_rectangle(
            window_x + 0.008, -0.392,
            0.059, 0.059,
            (0.76, 0.91, 0.92)
        )

        # Bingkai tengah
        draw_rectangle(
            window_x + 0.034, -0.40,
            0.007, 0.075,
            (0.55, 0.70, 0.72)
        )

        draw_rectangle(
            window_x, -0.367,
            0.075, 0.007,
            (0.55, 0.70, 0.72)
        )

    # --------------------------
    # MAILBOX
    # --------------------------

    mailbox_color = (
        tuple(c * 0.75 for c in wall_color)
        if not delivered
        else (0.55, 0.78, 0.60)
    )

    # Tiang mailbox
    draw_rectangle(
        x - 0.232, -0.76,
        0.025, 0.13,
        (0.48, 0.38, 0.34)
    )

    # Kotak mailbox
    draw_rectangle(
        x - 0.28, -0.63,
        0.12, 0.13,
        mailbox_color
    )

    # Tutup atas
    draw_rectangle(
        x - 0.29, -0.51,
        0.14, 0.025,
        tuple(min(c * 1.15, 1.0) for c in mailbox_color)
    )

    # Lubang surat
    draw_rectangle(
        x - 0.26, -0.55,
        0.08, 0.015,
        (0.35, 0.25, 0.25)
    )

    # --------------------------
    # DELIVERY INDICATOR
    # --------------------------

    if delivered:

        glColor3f(0.25, 0.65, 0.40)
        glLineWidth(4)

        glBegin(GL_LINES)

        glVertex2f(x - 0.07, -0.12)
        glVertex2f(x - 0.02, -0.18)

        glVertex2f(x - 0.02, -0.18)
        glVertex2f(x + 0.09, -0.06)

        glEnd()
