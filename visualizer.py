import pygame

# Constants
SIZE = 4 # Matches GameLogic
TILE_SIZE, MARGIN = 100, 15
WIDTH = SIZE * (TILE_SIZE + MARGIN) + MARGIN
HEIGHT = WIDTH + 100
COLORS = {
    0: (205, 193, 180), 2: (238, 228, 218), 4: (237, 224, 200),
    8: (242, 177, 121), 16: (245, 149, 99), 32: (246, 124, 95),
    64: (246, 94, 59), 128: (237, 207, 114), 256: (237, 204, 97),
    512: (237, 200, 80), 1024: (237, 197, 63), 2048: (237, 194, 46)
}

class Visualizer:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("2048")
        self.font = pygame.font.SysFont("arial", 40, bold=True)
        self.small_font = pygame.font.SysFont("arial", 18)

    def draw(self, grid, index, paused, auto_mode):
        self.screen.fill((187, 173, 160))
        
        # Iterate through rows and columns to maintain the 2D visual layout
        for r in range(SIZE):
            for c in range(SIZE):
                # CONVERSION: row/col to 1D index
                val = grid[r * SIZE + c]
                
                color = COLORS.get(val, (60, 58, 50))
                
                # Rectangle coordinates: x is based on columns, y is based on rows
                rect_x = c * (TILE_SIZE + MARGIN) + MARGIN
                rect_y = r * (TILE_SIZE + MARGIN) + MARGIN
                rect = (rect_x, rect_y, TILE_SIZE, TILE_SIZE)
                
                pygame.draw.rect(self.screen, color, rect, border_radius=5)
                
                if val != 0:
                    # Choose text color based on tile value (dark for light tiles, light for dark tiles)
                    text_color = (119, 110, 101) if val < 8 else (249, 246, 242)
                    text = self.font.render(str(val), True, text_color)
                    
                    # Center the text in the tile
                    text_rect = text.get_rect(center=(rect_x + TILE_SIZE / 2, rect_y + TILE_SIZE / 2))
                    self.screen.blit(text, text_rect)
        
        # UI Rendering
        mode_str = "Forward" if auto_mode == 1 else "Backward" if auto_mode == -1 else "Manual"
        status = f"Move: {index} | {mode_str} | {'PAUSED' if paused else 'RUNNING'}"
        txt = self.small_font.render(status, True, (255, 255, 255))
        self.screen.blit(txt, (20, WIDTH + 20))
        
        pygame.display.flip()