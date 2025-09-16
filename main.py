import pygame
import sys

'''
KESIMPULAN SEMENTARA
problem mendapatkan kordinat (x, y) pd nilai output sensor ultrasonik.
karna sensor ultrasonik hanya bisa mendeteksi jarak objek (y),
maka nilai x akan dibuat fix sesuai banyak sensor yg gunakan.
misal alat menggunakan 5 sensor, maka di ui nilai x adalah 1-5 (seperti grid).
'''

import pygame
import sys

# --- Konfigurasi ---
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
CM_TO_PX = 50  # 1 cm = 50 pixel
RECT_WIDTH_CM = 2
RECT_HEIGHT_CM = 1

# Hitung ukuran persegi panjang dalam pixel
RECT_WIDTH = int(RECT_WIDTH_CM * CM_TO_PX)
RECT_HEIGHT = int(RECT_HEIGHT_CM * CM_TO_PX)

# Inisialisasi pygame
pygame.init()
window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("UI Pygame - Persegi Hijau & Titik dari data.txt")

# Warna
WHITE = (255, 255, 255)
GREEN = (0, 200, 0)
RED = (255, 0, 0)

# Posisi persegi panjang (tengah bawah)
rect_x = (WINDOW_WIDTH - RECT_WIDTH) // 2
rect_y = WINDOW_HEIGHT - RECT_HEIGHT - 20  # 20 px dari bawah
rect_speed = 5  # kecepatan gerak pixel per frame

# Fungsi untuk menghitung koordinat titik dari data
def load_points(filename, rect_center_x, rect_top_y):
    points = []
    try:
        with open(filename, "r") as f:
            lines = f.readlines()
            for line in lines:
                parts = line.strip().split()
                if len(parts) == 2:
                    x_cm, y_cm = map(float, parts)
                    # Konversi cm ke pixel relatif terhadap persegi panjang
                    point_x = rect_center_x + int(x_cm * CM_TO_PX)
                    point_y = rect_top_y + int(y_cm * CM_TO_PX)
                    points.append((point_x, point_y))
    except FileNotFoundError:
        print("File data.txt tidak ditemukan.")
        sys.exit()
    return points

# Hitung posisi titik berdasarkan persegi panjang
def get_points(rect_x, rect_y):
    rect_center_x = rect_x + RECT_WIDTH // 2
    rect_top_y = rect_y
    return load_points("data.txt", rect_center_x, rect_top_y)



# Loop utama
running = True
save_points = []
clock = pygame.time.Clock()
while running:
    clock.tick(60)  # batasi 60 FPS
    i = 7
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Kontrol keyboard
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        rect_x -= rect_speed
    if keys[pygame.K_RIGHT]:
        rect_x += rect_speed
    if keys[pygame.K_UP]:
        rect_y -= rect_speed
    if keys[pygame.K_DOWN]:
        rect_y += rect_speed

    # Gambar background
    window.fill(WHITE)

    points = get_points(rect_x, rect_y)[:i]
    save_points.append(points)

    # Gambar persegi panjang hijau
    pygame.draw.rect(window, GREEN, (rect_x, rect_y, RECT_WIDTH, RECT_HEIGHT))

    # Gambar titik-titik (tetap statis)
    for j in save_points:
        for p in j:
            pygame.draw.circle(window, RED, p, 5)

    pygame.display.flip()
    i += 7

pygame.quit()
sys.exit()

