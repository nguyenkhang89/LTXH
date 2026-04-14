import pygame
import random

WIDTH, HEIGHT = 1000, 600
C_SERVERS = 3

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption(f"Mô hình M/M/{C_SERVERS}")
font_small = pygame.font.SysFont("Arial", 18, bold=True)
font_big = pygame.font.SysFont("Arial", 24, bold=True)

class Customer:
    def __init__(self):
        self.x, self.y = 50, HEIGHT//2 + 100
        self.target_x, self.target_y = 50, HEIGHT//2 + 100
        self.status = "WAITING"
    def update(self):
        self.x += (self.target_x - self.x) * 0.1
        self.y += (self.target_y - self.y) * 0.1
    def draw(self):
        color = (255, 165, 0) if self.status == "WAITING" else (255, 0, 0)
        pygame.draw.circle(screen, color, (int(self.x), int(self.y)), 15)

class Server:
    def __init__(self, x, y):
        self.x, self.y = x, y
        self.status = "IDLE"
        self.cust = None
        self.done_at = 0

servers = [Server(850, 200 + i*120) for i in range(C_SERVERS)]
customers = []; queue = []; frames = 0

while True:
    screen.fill((255, 255, 255))
    frames += 1
    if any(e.type == pygame.QUIT for e in pygame.event.get()): break

    if random.random() < 0.04:
        c = Customer(); customers.append(c); queue.append(c)

    for s in servers:
        if s.status == "IDLE" and queue:
            s.cust = queue.pop(0); s.status = "BUSY"; s.cust.status = "SERVED"
            s.done_at = frames + int(random.expovariate(1.0/120))
        if s.status == "BUSY":
            s.cust.target_x, s.cust.target_y = s.x-70, s.y
            if frames >= s.done_at:
                customers.remove(s.cust); s.status = "IDLE"; s.cust = None

    for i, c in enumerate(queue): c.target_x, c.target_y = 700 - (i*35), HEIGHT//2 + 100

    # HIỂN THỊ TIÊU ĐỀ VÀ GHI CHÚ
    screen.blit(font_big.render(f"MODEL M/M/{C_SERVERS}: He thong nhieu nhan vien, thoi gian phuc vu ngau nhien(Multi-server)", True, (0,0,0)), (20, 20))
    
    labels = [((255, 165, 0), "Khach đang đoi"), ((255, 0, 0), "Khach đang phuc vu"),
              ((0, 0, 255), "NV ranh"), ((0, 255, 0), "NV đang lam viec")]
    for i, (col, txt) in enumerate(labels):
        pygame.draw.rect(screen, col, (30, 70 + i*30, 20, 20))
        screen.blit(font_small.render(txt, True, (0,0,0)), (60, 68 + i*30))

    for s in servers:
        col = (0, 0, 255) if s.status == "IDLE" else (0, 255, 0)
        pygame.draw.rect(screen, col, (s.x-30, s.y-30, 60, 60), border_radius=8)
    for c in customers: c.update(); c.draw()
    
    screen.blit(font_small.render(f"Đang đoi: {len(queue)}", True, (0,0,0)), (WIDTH - 150, 25))
    pygame.display.flip()
    pygame.time.Clock().tick(60)