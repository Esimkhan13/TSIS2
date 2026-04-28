import pygame
import sys
import datetime

pygame.init()

WIDTH, HEIGHT = 1000, 700
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("TSIS 2 Paint")

canvas = pygame.Surface((WIDTH, HEIGHT))
canvas.fill((255, 255, 255))

clock = pygame.time.Clock()

color = (0, 0, 0)
brush_size = 5

tool = "pencil"

drawing = False
start_pos = None
last_pos = None

font = pygame.font.SysFont(None, 30)
typing = False
text = ""
text_pos = (0, 0)


# 🔵 Flood Fill
def flood_fill(surface, x, y, new_color):
    target_color = surface.get_at((x, y))
    if target_color == new_color:
        return

    stack = [(x, y)]

    while stack:
        px, py = stack.pop()

        if 0 <= px < WIDTH and 0 <= py < HEIGHT:
            if surface.get_at((px, py)) == target_color:
                surface.set_at((px, py), new_color)

                stack.append((px + 1, py))
                stack.append((px - 1, py))
                stack.append((px, py + 1))
                stack.append((px, py - 1))


while True:
    screen.blit(canvas, (0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # 🎹 Keyboard
        if event.type == pygame.KEYDOWN:

            if typing:
                if event.key == pygame.K_RETURN:
                    img = font.render(text, True, color)
                    canvas.blit(img, text_pos)
                    typing = False
                elif event.key == pygame.K_ESCAPE:
                    typing = False
                elif event.key == pygame.K_BACKSPACE:
                    text = text[:-1]
                else:
                    text += event.unicode

            else:
                if event.key == pygame.K_p:
                    tool = "pencil"
                if event.key == pygame.K_l:
                    tool = "line"
                if event.key == pygame.K_r:
                    tool = "rect"
                if event.key == pygame.K_c:
                    tool = "circle"
                if event.key == pygame.K_s:
                    tool = "square"
                if event.key == pygame.K_t:
                    tool = "triangle"
                if event.key == pygame.K_e:
                    tool = "eraser"
                if event.key == pygame.K_f:
                    tool = "fill"
                if event.key == pygame.K_x:
                    tool = "text"

                if event.key == pygame.K_1:
                    brush_size = 2
                if event.key == pygame.K_2:
                    brush_size = 5
                if event.key == pygame.K_3:
                    brush_size = 10

                # 💾 Save
                if event.key == pygame.K_s and pygame.key.get_mods() & pygame.KMOD_CTRL:
                    filename = datetime.datetime.now().strftime("save_%Y%m%d_%H%M%S.png")
                    pygame.image.save(canvas, filename)

        # 🖱 Mouse
        if event.type == pygame.MOUSEBUTTONDOWN:
            drawing = True
            start_pos = event.pos
            last_pos = event.pos

            if tool == "fill":
                flood_fill(canvas, event.pos[0], event.pos[1], color)

            if tool == "text":
                typing = True
                text = ""
                text_pos = event.pos

        if event.type == pygame.MOUSEBUTTONUP:
            drawing = False

            if tool == "line":
                pygame.draw.line(canvas, color, start_pos, event.pos, brush_size)

            if tool == "rect":
                rect = pygame.Rect(start_pos, (event.pos[0]-start_pos[0], event.pos[1]-start_pos[1]))
                pygame.draw.rect(canvas, color, rect, brush_size)

            if tool == "circle":
                radius = int(((event.pos[0]-start_pos[0])**2 + (event.pos[1]-start_pos[1])**2)**0.5)
                pygame.draw.circle(canvas, color, start_pos, radius, brush_size)

            if tool == "square":
                size = max(abs(event.pos[0]-start_pos[0]), abs(event.pos[1]-start_pos[1]))
                rect = pygame.Rect(start_pos, (size, size))
                pygame.draw.rect(canvas, color, rect, brush_size)

            if tool == "triangle":
                x1, y1 = start_pos
                x2, y2 = event.pos
                pygame.draw.polygon(canvas, color, [(x1, y2), ((x1+x2)//2, y1), (x2, y2)], brush_size)

        if event.type == pygame.MOUSEMOTION and drawing:

            if tool == "pencil":
                pygame.draw.line(canvas, color, last_pos, event.pos, brush_size)
                last_pos = event.pos

            if tool == "eraser":
                pygame.draw.line(canvas, (255, 255, 255), last_pos, event.pos, brush_size)
                last_pos = event.pos

    # ✏️ Line preview
    if drawing and tool == "line":
        temp = canvas.copy()
        pygame.draw.line(temp, color, start_pos, pygame.mouse.get_pos(), brush_size)
        screen.blit(temp, (0, 0))

    # 🔤 Text preview
    if typing:
        img = font.render(text, True, color)
        screen.blit(img, text_pos)

    # UI text
    info = font.render(f"Tool: {tool} | Size: {brush_size}", True, (0, 0, 0))
    screen.blit(info, (10, 10))

    pygame.display.flip()
    clock.tick(60)