import pygame
import random

# Initialize pygame
pygame.init()
SIZE = (400, 550)
screen = pygame.display.set_mode(SIZE)
pygame.display.set_caption("Block Builder")
clock = pygame.time.Clock()
running = True

# Grid settings
CELL_SIZE = 25
COLS = 10
ROWS = 20
GRID_X = 75  # Left offset to center play area
GRID_Y = 50  # Top offset for score

# Tetromino shapes: list of (x, y) offsets from center
SHAPES = {
    'I': [(0, -1), (0, 0), (0, 1), (0, 2)],
    'O': [(0, 0), (1, 0), (0, 1), (1, 1)],
    'T': [(-1, 0), (0, 0), (1, 0), (0, 1)],
    'L': [(0, -1), (0, 0), (0, 1), (1, 1)]
}

COLORS = {'I': 'cyan', 'O': 'yellow', 'T': 'purple', 'L': 'orange'}

class Block(pygame.sprite.Sprite):
    def __init__(self, grid_x, grid_y, color):
        super().__init__()
        self.grid_x = grid_x
        self.grid_y = grid_y
        self.color = color

        # TODO 1: Create the block image and set its position
        # Hint: Create a pygame.Surface([CELL_SIZE, CELL_SIZE])
        # Fill it with the color parameter using self.image.fill(color)
        # Calculate pixel position: x = grid_x * CELL_SIZE + GRID_X
        # Set self.rect using get_rect(topleft=(pixel_x, pixel_y))
        pass

    def update_position(self):
        self.rect.x = self.grid_x * CELL_SIZE + GRID_X
        self.rect.y = self.grid_y * CELL_SIZE + GRID_Y

class Tetromino:
    def __init__(self, shape_type):
        self.shape_type = shape_type
        self.color = COLORS[shape_type]
        self.center_x = COLS // 2
        self.center_y = 1
        self.offsets = [list(pos) for pos in SHAPES[shape_type]]
        self.blocks = pygame.sprite.Group()
        self.create_blocks()

    def create_blocks(self):
        self.blocks.empty()
        for ox, oy in self.offsets:
            block = Block(self.center_x + ox, self.center_y + oy, self.color)
            self.blocks.add(block)

    def move(self, dx, dy):
        self.center_x += dx
        self.center_y += dy
        for block, offset in zip(self.blocks, self.offsets):
            block.grid_x = self.center_x + offset[0]
            block.grid_y = self.center_y + offset[1]
            block.update_position()

    def get_positions(self):
        return [(self.center_x + ox, self.center_y + oy) for ox, oy in self.offsets]

    def rotate(self):
        # TODO 6: Rotate the tetromino 90 degrees clockwise
        # Hint: For clockwise rotation, new position = (old_y, -old_x)
        # 1. Calculate new offsets for each block
        # 2. Check if rotation is valid using check_collision
        # 3. If valid, update self.offsets and recreate blocks
        # Note: Skip rotation for 'O' shape (it's a square)
        pass

def check_collision(tetromino, dx=0, dy=0):
    # TODO 3: Check if the tetromino would collide after moving by (dx, dy)
    # Hint: For each position in tetromino.get_positions():
    # 1. Calculate new position: new_x = x + dx, new_y = y + dy
    # 2. Check wall collision: new_x < 0 or new_x >= COLS
    # 3. Check floor collision: new_y >= ROWS
    # 4. Check block collision: grid[new_y][new_x] is not None
    # Return True if ANY collision found, False if move is safe
    pass

def lock_piece(tetromino):
    # TODO 4: Lock the tetromino into the grid
    # Hint: For each block in tetromino.blocks:
    # 1. Get its grid position (block.grid_x, block.grid_y)
    # 2. Store the block in grid[grid_y][grid_x]
    # 3. Add the block to placed_blocks sprite group
    pass

def clear_lines():
    # TODO 5: Check for and clear complete lines
    # Hint:
    # 1. Loop through each row from bottom to top (ROWS-1 down to 0)
    # 2. Check if row is full: all cells in grid[row] are not None
    # 3. If full: remove those blocks from placed_blocks, clear the row
    # 4. Move all blocks above down by 1 row
    # 5. Return number of lines cleared for scoring
    pass

def spawn_tetromino():
    shape = random.choice(list(SHAPES.keys()))
    return Tetromino(shape)

def game_over_screen():
    global running
    screen.fill("gray20")
    font = pygame.font.Font(None, 48)
    text = font.render("Game Over", True, "white")
    score_display = font.render(f"Score: {score}", True, "white")
    screen.blit(text, text.get_rect(center=(SIZE[0]//2, SIZE[1]//2 - 30)))
    screen.blit(score_display, score_display.get_rect(center=(SIZE[0]//2, SIZE[1]//2 + 30)))
    pygame.display.flip()
    pygame.time.wait(3000)
    running = False

# Game state
grid = [[None for _ in range(COLS)] for _ in range(ROWS)]
placed_blocks = pygame.sprite.Group()
current = spawn_tetromino()
score = 0
fall_timer = 0
fall_speed = 30  # Frames between automatic falls
move_timer = 0
move_delay = 5   # Frames between repeated moves

font = pygame.font.Font(None, 36)

# Main game loop
while running:
    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                current.rotate()

    # TODO 2: Implement movement controls
    # Hint: Use pygame.key.get_pressed() for arrow keys
    # Left arrow: if not check_collision(current, -1, 0), move left
    # Right arrow: if not check_collision(current, 1, 0), move right
    # Down arrow: if not check_collision(current, 0, 1), move down (soft drop)
    # Use move_timer to prevent moving too fast
    pass

    # Automatic falling
    fall_timer += 1
    if fall_timer >= fall_speed:
        fall_timer = 0
        if not check_collision(current, 0, 1):
            current.move(0, 1)
        else:
            lock_piece(current)
            lines = clear_lines()
            if lines:
                score += lines * 100
            current = spawn_tetromino()
            if check_collision(current, 0, 0):
                game_over_screen()

    # Drawing
    screen.fill("gray20")

    # Draw play area background
    pygame.draw.rect(screen, "gray10",
                     (GRID_X, GRID_Y, COLS * CELL_SIZE, ROWS * CELL_SIZE))

    # Draw grid lines
    for i in range(COLS + 1):
        x = GRID_X + i * CELL_SIZE
        pygame.draw.line(screen, "gray30", (x, GRID_Y), (x, GRID_Y + ROWS * CELL_SIZE))
    for i in range(ROWS + 1):
        y = GRID_Y + i * CELL_SIZE
        pygame.draw.line(screen, "gray30", (GRID_X, y), (GRID_X + COLS * CELL_SIZE, y))

    # Draw placed blocks and current piece
    placed_blocks.draw(screen)
    current.blocks.draw(screen)

    # Draw score
    score_text = font.render(f"Score: {score}", True, "white")
    screen.blit(score_text, (GRID_X, 15))

    pygame.display.flip()
    clock.tick(30)

pygame.quit()
