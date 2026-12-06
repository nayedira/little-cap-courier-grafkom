import random
import math
from OpenGL.GL import *

particles = []

def spawn_particles(x, y, amount=15, style="pickup"):
    for i in range(amount):
        angle = random.uniform(0, math.pi * 2)

        if style == "win":
            speed = random.uniform(0.35, 0.85)
            colors = [
                (1.0, 0.75, 0.35),
                (1.0, 0.55, 0.65),
                (0.65, 0.85, 1.0),
                (0.75, 1.0, 0.75),
                (1.0, 0.95, 0.65)
            ]
        else:
            speed = random.uniform(0.25, 0.65)
            colors = [
                (1.0, 0.85, 0.45),
                (1.0, 0.65, 0.75),
                (0.75, 0.9, 1.0),
                (1.0, 1.0, 0.8)
            ]

        color = random.choice(colors)

        particles.append({
            "x": x,
            "y": y,
            "vx": math.cos(angle) * speed,
            "vy": math.sin(angle) * speed,
            "life": random.uniform(0.8, 1.4),
            "max_life": 1.4,
            "size": random.uniform(0.012, 0.024),
            "color": color,
            "rotation": random.uniform(0, 360),
            "rotation_speed": random.uniform(-220, 220),
            "style": style
        })


def update_particles(delta_time):
    for particle in particles[:]:
        particle["x"] += particle["vx"] * delta_time
        particle["y"] += particle["vy"] * delta_time

        particle["vy"] -= 0.45 * delta_time

        particle["rotation"] += (
            particle["rotation_speed"] * delta_time
        )

        particle["life"] -= delta_time

        if particle["life"] <= 0:
            particles.remove(particle)


def draw_star(x, y, size, rotation):
    glPushMatrix()
    glTranslatef(x, y, 0)
    glRotatef(rotation, 0, 0, 1)

    glBegin(GL_TRIANGLE_FAN)
    glVertex2f(0, 0)

    for i in range(11):
        angle = math.pi / 2 + i * math.pi / 5

        if i % 2 == 0:
            radius = size
        else:
            radius = size * 0.42

        glVertex2f(
            math.cos(angle) * radius,
            math.sin(angle) * radius
        )

    glEnd()
    glPopMatrix()


def draw_confetti(x, y, size, rotation):
    glPushMatrix()
    glTranslatef(x, y, 0)
    glRotatef(rotation, 0, 0, 1)

    glBegin(GL_QUADS)
    glVertex2f(-size * 0.45, -size)
    glVertex2f(size * 0.45, -size)
    glVertex2f(size * 0.45, size)
    glVertex2f(-size * 0.45, size)
    glEnd()

    glPopMatrix()


def draw_particles():
    glDisable(GL_TEXTURE_2D)

    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)

    glDisable(GL_DEPTH_TEST)

    for particle in particles:
        color = particle["color"]

        alpha = max(
            0,
            min(1, particle["life"] / 0.5)
        )

        glColor4f(
            color[0],
            color[1],
            color[2],
            alpha
        )

        if particle["style"] == "win":
            draw_confetti(
                particle["x"],
                particle["y"],
                particle["size"],
                particle["rotation"]
            )

            draw_star(
                particle["x"],
                particle["y"],
                particle["size"] * 1.1,
                particle["rotation"]
            )

        else:
            draw_star(
                particle["x"],
                particle["y"],
                particle["size"],
                particle["rotation"]
            )

    glColor4f(1, 1, 1, 1)

    glDisable(GL_BLEND)
