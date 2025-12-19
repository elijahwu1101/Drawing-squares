import pygame
import sys

pygame.init()
screen_width = 500
screen_height = screen_width
screen = pygame.display.set_mode((screen_width, screen_height))
Box_size = 30
Box_gap = 3
Box_row = 20
Box_column = 20
Box_colors = [[(0, 128, 255) for _ in range(Box_column)] for _ in range(Box_row)]
WHITE = (255, 255, 255)

Grid_height = (Box_column * Box_size + ((Box_column - 1) * Box_gap))
Grid_width = (Box_row * Box_size + ((Box_row - 1) * Box_gap))

Margin_x = (screen_width - Grid_width) // 2
Margin_y = (screen_height - Grid_height) // 2

screen.fill((30, 30, 30))

for row in range(Box_row):
	for column in range(Box_column):
		x = Margin_x + (column * (Box_size + Box_gap))
		y = Margin_y + (row * (Box_size + Box_gap))
		rect = pygame.Rect(x, y, Box_size, Box_size)
		pygame.draw.rect(screen, Box_colors[row][column], rect)
		pygame.draw.rect(screen, WHITE, rect, 1)

pygame.display.flip()

# simple event loop to keep window open
while True:
	for event in pygame.event.get():
		if event.type == pygame.QUIT:
			pygame.quit()
			sys.exit()
