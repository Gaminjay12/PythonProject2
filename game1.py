import pygame
import sys

pygame.init()

# Set up display
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Spacebar Timer")

# Timer variables
start_time = pygame.time.get_ticks()  # Get initial time in milliseconds
timer_duration = 5000  # 5 second in milliseconds
space_pressed = False


# Box and cursor setup
box_rect = pygame.Rect(350, 275, 100, 50)  # Centered box
cursor_width, cursor_height = 10, 50
cursor_x = 0  # Start at left edge of screen
cursor_speed = 6  # pixels per frame
clock = pygame.time.Clock()
success = False
fail = False

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                # Check if cursor is inside the box when space is pressed
                if box_rect.left <= cursor_x <= box_rect.right - cursor_width:
                    success = True
                space_pressed = True
            if event.key == pygame.K_ESCAPE:
                running = False


    # Move cursor
    cursor_x += cursor_speed
    # If cursor passes the box and space wasn't pressed, fail
    if cursor_x > box_rect.right and not space_pressed and not success:
        fail = True
        running = False
    # Stop cursor at right edge
    if cursor_x > WIDTH:
        cursor_x = WIDTH


    screen.fill((0, 0, 0))
    pygame.draw.rect(screen, (255, 255, 255), box_rect, 2)  # Draw box
    pygame.draw.rect(screen, (255, 255, 255), (cursor_x, box_rect.top, cursor_width, cursor_height))  # Draw cursor
    font = pygame.font.SysFont(None, 36)
    if success:
        text = font.render('Success!', True, (0, 255, 0))
        screen.blit(text, (box_rect.left, box_rect.bottom + 20))
    elif fail:
        text = font.render('Failed!', True, (255, 0, 0))
        screen.blit(text, (box_rect.left, box_rect.bottom + 20))
    pygame.display.flip()
    clock.tick(60)


    # Remove timer-based fail, now fail is based on cursor passing the box

pygame.quit()
sys.exit()