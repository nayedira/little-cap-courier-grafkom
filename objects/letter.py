from OpenGL.GL import *

def draw_rectangle(x, y, width, height, color):
    glColor3f(*color)

    glBegin(GL_QUADS)
    glVertex2f(x, y)
    glVertex2f(x + width, y)
    glVertex2f(x + width, y + height)
    glVertex2f(x, y + height)
    glEnd()


def draw_letter(x, y, scale=1.0, color=(1.0, 0.88, 0.62)):
    paper = color

    fold = (
        color[0] * 0.85,
        color[1] * 0.78,
        color[2] * 0.85
    )

    stamp = (
        0.95,
        0.45,
        0.52
    )

    glPushMatrix()
    glTranslatef(x, y, 0)
    glScalef(scale, scale, 1)

    # Badan surat
    draw_rectangle(-0.07, -0.06, 0.14, 0.12, paper)

    # Lipatan
    glColor3f(*fold)

    glBegin(GL_TRIANGLES)
    glVertex2f(-0.07, 0.06)
    glVertex2f(0.07, 0.06)
    glVertex2f(0, -0.01)
    glEnd()

    # Garis surat
    glColor3f(0.75, 0.55, 0.42)

    glBegin(GL_LINES)
    glVertex2f(-0.045, -0.025)
    glVertex2f(0.045, -0.025)

    glVertex2f(-0.045, -0.045)
    glVertex2f(0.025, -0.045)
    glEnd()

    # Stempel
    glColor3f(*stamp)

    glBegin(GL_TRIANGLES)
    glVertex2f(0.025, 0.035)
    glVertex2f(0.055, 0.035)
    glVertex2f(0.04, 0.005)
    glEnd()

    glPopMatrix()


def draw_carried_letter(color=(1.0, 0.88, 0.62)):
    draw_letter(0.0, 0.18, 0.65, color)
