import pygame

pygame.init()

width = 400
height = 400
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Multi Animations")
clock = pygame.time.Clock()
center = (width // 2, height // 2)


class Triangle:
    def __init__(self, center):
        self.cx, self.cy = center
        self.bg_color = (20, 20, 30)
        self.tri_color = (0, 150, 255)
        self.size = 40
        self.min_size = 25
        self.max_size = 110
        self.step = 2

    def update(self):
        self.size += self.step
        if self.size >= self.max_size or self.size <= self.min_size:
            self.step = -self.step
        return None

    def draw(self, surf):
        top_point = (self.cx, self.cy - self.size)
        left_point = (self.cx - self.size, self.cy + self.size)
        right_point = (self.cx + self.size, self.cy + self.size)
        surf.fill(self.bg_color)
        pygame.draw.polygon(surf, self.tri_color, [top_point, left_point, right_point])


class Box:
    def __init__(self, center):
        self.center = center
        self.bg_color = (0, 0, 0)
        self.box_color = (0, 255, 255)
        self.box = pygame.Rect(0, 0, 20, 20)
        self.box.center = self.center
        self.step = 5
        self.min_size = 20
        self.max_size = 200
        self.cycles = 0

    def update(self):
        self.box.width += self.step
        self.box.height += self.step
        if self.box.height >= self.max_size or self.box.width <= self.min_size:
            self.step = -self.step
            self.cycles += 1
            if self.cycles >= 2:
                return Triangle(self.center)
        self.box.center = self.center
        return None

    def draw(self, surf):
        surf.fill(self.bg_color)
        pygame.draw.rect(surf, self.box_color, self.box)


class Circle:
    def __init__(self, center):
        self.center = center
        self.circle_color = (255, 0, 0)
        self.bg_color = (0, 0, 0)
        self.radius = 60
        self.step = 2
        self.radius_max = 160

    def update(self):
        self.radius += self.step
        if self.radius >= self.radius_max:
            return Box(self.center)
        return None

    def draw(self, surf):
        surf.fill(self.bg_color)
        pygame.draw.circle(surf, self.circle_color, self.center, self.radius)


active = Circle(center)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    next_state = active.update()
    if next_state is not None:
        active = next_state

    active.draw(screen)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()