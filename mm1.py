import pygame
import random

# Cấu hình
WIDTH, HEIGHT = 900, 500
FPS = 60

# Màu sắc
ORANGE = (255, 165, 0)     
BLUE = (0, 0, 255)         
GREEN = (0, 255, 0)        
RED = (255, 0, 0)          
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mô hình M/M/1")
clock = pygame.time.Clock()
# Font cho ghi chú và font to cho tiêu đề
font_small = pygame.font.SysFont("Arial", 18, bold=True)
font_big = pygame.font.SysFont("Arial", 24, bold=True)

class Customer:
    def __init__(self):
        self.x, self.y = 50, HEIGHT//2 + 50
        self.target_x, self.target_y = 50, HEIGHT//2 + 50
        self.status = "WAITING"
    def update(self):
        self.x += (self.target_x - self.x) * 0.1
        self.y += (self.target_y - self.y) * 0.1
    def draw(self):
        color = ORANGE if self.status == "WAITING" else RED
        pygame.draw.circle(screen, color, (int(self.x), int(self.y)), 15)

server_pos = (800, HEIGHT//2 + 50)
server_status = "IDLE"
current_customer = None
finish_time = 0
customers = []; queue = []; frames = 0

running = True
while running:
    screen.fill(WHITE)
    frames += 1
    for event in pygame.event.get():
        if event.type == pygame.QUIT: running = False

    if random.random() < 0.02:
        c = Customer(); customers.append(c); queue.append(c)

    if server_status == "IDLE" and queue:
        current_customer = queue.pop(0); server_status = "BUSY"
        current_customer.status = "SERVED"
        finish_time = frames + int(random.expovariate(1.0 / 100))

    if server_status == "BUSY":
        current_customer.target_x, current_customer.target_y = server_pos[0]-70, server_pos[1]
        if frames >= finish_time:
            customers.remove(current_customer); server_status = "IDLE"; current_customer = None

    for i, c in enumerate(queue): c.target_x, c.target_y = 650 - (i*35), HEIGHT//2 + 50

    # 1. DÒNG CHỮ TIÊU ĐỀ (Giữ theo ảnh bạn gửi)
    title_text = "MODEL M/M/1: 1 Nhan vien - Phuc vu ngau nhien (Exponential)"
    screen.blit(font_big.render(title_text, True, BLACK), (20, 20))

    # 2. BẢNG GHI CHÚ (Legend)
    labels = [(ORANGE, "Khach đang đoi (Cam)"), (RED, "Khach đang phuc vu (Đo)"),
              (BLUE, "Nhan vien ranh (Xanh duong)"), (GREEN, "Nhan vien đang lam viec (Xanh la)")]
    for i, (col, txt) in enumerate(labels):
        pygame.draw.rect(screen, col, (30, 70 + i*30, 20, 20))
        screen.blit(font_small.render(txt, True, BLACK), (60, 68 + i*30))

    # Vẽ Nhân viên & Khách
    s_col = BLUE if server_status == "IDLE" else GREEN
    pygame.draw.rect(screen, s_col, (server_pos[0]-30, server_pos[1]-30, 60, 60), border_radius=8)
    for c in customers: c.update(); c.draw()
    
    screen.blit(font_small.render(f"Đang đoi: {len(queue)}", True, BLACK), (WIDTH - 150, 25))
    pygame.display.flip()
    clock.tick(FPS)
pygame.quit()