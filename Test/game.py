import pygame
import sys
import math

CELL_SIZE = 40
GRID_COLOR = (200, 200, 200)
BG_COLOR = (255, 255, 255)
pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Cờ Caro")
board = {}
current_player = "X"
winner = None
scale = 1.0
offset_x, offset_y = 0, 0
score_X = 0
score_O = 0

def draw_board():
    screen.fill(BG_COLOR)
    width, height = screen.get_size()
    current_cell_size = CELL_SIZE * scale
    start_cx = math.floor(offset_x / current_cell_size)
    start_cy = math.floor(offset_y / current_cell_size)
    end_cx = start_cx + math.ceil(width / current_cell_size) + 1
    end_cy = start_cy + math.ceil(height / current_cell_size) + 1
    for cx in range(start_cx, end_cx):
        x = cx * current_cell_size - offset_x
        pygame.draw.line(screen, GRID_COLOR, (x, 0), (x, height))
    for cy in range(start_cy, end_cy):
        y = cy * current_cell_size - offset_y
        pygame.draw.line(screen, GRID_COLOR, (0, y), (width, y))
    font = pygame.font.SysFont(None, int(current_cell_size * 0.8))  # Thu nhỏ font một chút để vừa ô
    for (x, y), player in board.items():
        px = x * current_cell_size - offset_x
        py = y * current_cell_size - offset_y
        if -current_cell_size < px < width and -current_cell_size < py < height:
            color = (255, 0, 0) if player == "X" else (0, 0, 255)  # X màu đỏ, O màu xanh
            text = font.render(player, True, color)
            text_rect = text.get_rect(center=(px + current_cell_size // 2, py + current_cell_size // 2))
            screen.blit(text, text_rect)
    score_font = pygame.font.SysFont(None, 30)
    score_text = score_font.render(f"X win: {score_X}   O win: {score_O}", True, (0, 0, 0))
    screen.blit(score_text, (10, 10))
    btn_rect = None
    if winner:
        font_big = pygame.font.SysFont(None, 60)
        msg = font_big.render(f"{winner} WIN!", True, (255, 0, 0) if winner == "X" else (0, 0, 255))
        msg_rect = msg.get_rect(center=(width // 2, 50))
        screen.blit(msg, msg_rect)
        btn_font = pygame.font.SysFont(None, 40)
        btn_text = btn_font.render("REPLAY", True, (255, 255, 255))
        btn_rect = pygame.Rect(width // 2 - 60, 100, 120, 50)
        pygame.draw.rect(screen, (0, 128, 0), btn_rect)
        screen.blit(btn_text, btn_text.get_rect(center=btn_rect.center))
    return btn_rect

def check_win(x, y, player):
    directions = [(1, 0), (0, 1), (1, 1), (1, -1)]
    for dx, dy in directions:
        count = 1
        for dir in [1, -1]:
            nx, ny = x, y
            while True:
                nx += dx * dir
                ny += dy * dir
                if board.get((nx, ny)) == player:
                    count += 1
                else:
                    break
        if count >= 5:
            return True
    return False

def reset_game():
    global board, current_player, winner
    board = {}
    current_player = "X"
    winner = None

def main():
    global current_player, winner, scale, offset_x, offset_y, score_X, score_O
    clock = pygame.time.Clock()
    dragging = False
    last_mouse_pos = (0, 0)
    while True:
        btn_rect = draw_board()
        current_cell_size = CELL_SIZE * scale
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = event.pos
                if event.button == 1:
                    if winner and btn_rect and btn_rect.collidepoint(mx, my):
                        reset_game()
                    elif not winner:
                        gx = math.floor((mx + offset_x) / current_cell_size)
                        gy = math.floor((my + offset_y) / current_cell_size)
                        if (gx, gy) not in board:
                            board[(gx, gy)] = current_player
                            if check_win(gx, gy, current_player):
                                winner = current_player
                                if winner == "X":
                                    score_X += 1
                                else:
                                    score_O += 1
                            else:
                                current_player = "O" if current_player == "X" else "X"
                elif event.button == 3:
                    dragging = True
                    last_mouse_pos = event.pos
                elif event.button == 4:
                    scale = min(3.0, scale + 0.1)
                elif event.button == 5:
                    scale = max(0.3, scale - 0.1)
            elif event.type == pygame.MOUSEBUTTONUP:
                if event.button == 3:
                    dragging = False
            elif event.type == pygame.MOUSEMOTION and dragging:
                mx, my = event.pos
                dx = mx - last_mouse_pos[0]
                dy = my - last_mouse_pos[1]
                offset_x -= dx
                offset_y -= dy
                last_mouse_pos = event.pos
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    offset_x -= current_cell_size
                elif event.key == pygame.K_RIGHT:
                    offset_x += current_cell_size
                elif event.key == pygame.K_UP:
                    offset_y -= current_cell_size
                elif event.key == pygame.K_DOWN:
                    offset_y += current_cell_size
        pygame.display.flip()
        clock.tick(60)
if __name__ == "__main__":
    main()