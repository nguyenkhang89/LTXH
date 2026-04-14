import pygame
import random

# Khởi tạo Pygame
pygame.init()

# Cấu hình màn hình
WIDTH, HEIGHT = 900, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mô phỏng M/G/1 - Sieu Thi")

# Màu sắc
WHITE  = (255, 255, 255)
BLACK  = (0, 0, 0)
ORANGE = (255, 165, 0) # Khách đợi
BLUE   = (0, 0, 255)   # NV rảnh
GREEN  = (0, 255, 0)   # NV bận
RED    = (255, 0, 0)   # Khách đang phục vụ

# Font chữ (Dùng font mặc định để tránh lỗi đen màn hình do không tìm thấy font)
font_title = pygame.font.SysFont(None, 30)
font_legend = pygame.font.SysFont(None, 24)

class Customer:
    def __init__(self):
        self.x, self.y = 50, 350
        self.target_x, self.target_y = 50, 350
        self.status = "WAITING"
    def update(self):
        self.x += (self.target_x - self.x) * 0.1
        self.y += (self.target_y - self.y) * 0.1
    def draw(self, surf):
        color = ORANGE if self.status == "WAITING" else RED
        pygame.draw.circle(surf, color, (int(self.x), int(self.y)), 15)

# Khởi tạo biến
server_pos = (800, 350)
server_status = "IDLE"
current_customer = None
finish_time = 0
customers = []
waiting_queue = []
frames = 0
clock = pygame.time.Clock()

running = True
while running:
    # 1. Xử lý sự kiện (Quan trọng để không bị treo cửa sổ)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 2. Cập nhật logic
    frames += 1
    
    # Khách đến
    if random.random() < 0.02:
        c = Customer()
        customers.append(c)
        waiting_queue.append(c)

    # Phục vụ khách
    if server_status == "IDLE" and waiting_queue:
        current_customer = waiting_queue.pop(0)
        server_status = "BUSY"
        current_customer.status = "SERVED"
        service_duration = 120 # G: Cố định 2 giây
        finish_time = frames + service_duration

    if server_status == "BUSY":
        current_customer.target_x, current_customer.target_y = server_pos[0]-70, server_pos[1]
        if frames >= finish_time:
            if current_customer in customers:
                customers.remove(current_customer)
            server_status = "IDLE"
            current_customer = None

    for i, c in enumerate(waiting_queue):
        c.target_x = 650 - (i * 35)

    # 3. Vẽ lên màn hình
    screen.fill(WHITE) # Luôn xoá màn hình trước khi vẽ

    # Vẽ Tiêu đề
    title_img = font_title.render("MODEL M/G/1: 1 Nhan vien - Thoi gian co dinh", True, BLACK)
    screen.blit(title_img, (20, 20))

    # Vẽ Ghi chú (Legend)
    labels = [(ORANGE, "Khach dang doi (Cam)"), (RED, "Khach dang phuc vu (Do)"),
              (BLUE, "Nhan vien ranh (Xanh duong)"), (GREEN, "Nhan vien dang lam viec (Xanh la)")]
    for i, (col, txt) in enumerate(labels):
        pygame.draw.rect(screen, col, (30, 70 + i*35, 25, 25))
        txt_img = font_legend.render(txt, True, BLACK)
        screen.blit(txt_img, (70, 75 + i*35))

    # Vẽ Nhân viên
    s_col = BLUE if server_status == "IDLE" else GREEN
    pygame.draw.rect(screen, s_col, (server_pos[0]-35, server_pos[1]-35, 70, 70))
    
    # Vẽ Khách
    for c in customers:
        c.update()
        c.draw(screen)

    # Cập nhật hiển thị (Cực kỳ quan trọng để tránh màn hình đen)
    pygame.display.update()
    clock.tick(60)

pygame.quit()