import pygame, random

pygame.init()

WINDOW_SIZE = 1000
num_rectangles = 10
spacing = 2
RECTANGLE_WIDTH = (WINDOW_SIZE - (num_rectangles * spacing)) // num_rectangles
total_width = num_rectangles * RECTANGLE_WIDTH + (num_rectangles - 1) * spacing
offset = (WINDOW_SIZE - total_width) // 2

WINDOW = pygame.display.set_mode((WINDOW_SIZE, WINDOW_SIZE))
pygame.display.set_caption('Sorting Algorithm Visualisation')

#Variables
clock = pygame.time.Clock()
FPS = 7

#Colors

PINK = (255, 70, 162)
PURPLE = (157, 0, 255)
LIME = (50, 205, 50)
LIGHT_BLUE = (173, 216, 230)
BABY_PINK = (255, 231, 233)
BLACK = (0, 0, 0)

class Rectangle:
	def __init__(self, color, x, height):
		self.color = color
		self.x = x
		self.width = RECTANGLE_WIDTH
		self.height = height
		self.value = height

	def select(self):
		self.color = PINK

	def unselect(self):
		self.color = PURPLE

	def set_smallest(self):
		self.color = LIME

	def set_sorted(self):
		self.color = LIGHT_BLUE

def create_rectangles():
	rectangles = []
	heights = []

	x = offset
	for i in range(num_rectangles):
		height = random.randint(30, 800)
		rect = Rectangle(PINK, x, height)
		rectangles.append(rect)
		x += RECTANGLE_WIDTH + spacing

	return rectangles

def draw_rectangles(rectangles):
	WINDOW.fill(BABY_PINK)

	for rect in rectangles:
		pygame.draw.rect(WINDOW, rect.color, (rect.x, WINDOW_SIZE - rect.height, rect.width, rect.height))
		pygame.draw.line(WINDOW, BLACK, (rect.x + rect.width, WINDOW_SIZE), (rect.x + rect.width, WINDOW_SIZE - rect.height))
		pygame.draw.line(WINDOW, BLACK, (rect.x, WINDOW_SIZE), (rect.x, WINDOW_SIZE - rect.height))
		pygame.draw.line(WINDOW, BLACK, (rect.x, WINDOW_SIZE - rect.height), (rect.x + rect.width, WINDOW_SIZE - rect.height))

		font = pygame.font.SysFont('Futura', 25)
		text = font.render(str(rect.value), True, BLACK)
		text_rect = text.get_rect(center=(rect.x + rect.width/2, WINDOW_SIZE - rect.height/2))
		WINDOW.blit(text, text_rect)


def selection_sort(rectangles):
	for i in range(num_rectangles):
		min_index = i
		rectangles[i].set_smallest()

		for j in range(i + 1, num_rectangles):
			rectangles[j].select()
			draw_rectangles(rectangles)
			yield
			pygame.time.delay(500)

			if rectangles[j].height < rectangles[min_index].height:
				rectangles[min_index].unselect()
				min_index = j

			rectangles[min_index].set_smallest()
			draw_rectangles(rectangles)
			rectangles[j].unselect()

			yield

		rectangles[i].x, rectangles[min_index].x = rectangles[min_index].x, rectangles[i].x
		rectangles[i], rectangles[min_index] = rectangles[min_index], rectangles[i]

		rectangles[min_index].unselect()
		rectangles[i].set_sorted()

		draw_rectangles(rectangles)
		yield
		pygame.time.delay(200)


def bubble_sort(rectangles):
	for i in range(num_rectangles - 1):
		swapped = False
		for j in range(num_rectangles - i - 1):
			rectangles[j].select()
			rectangles[j + 1].set_smallest()
			draw_rectangles(rectangles)
			yield
			pygame.time.delay(500)

			if rectangles[j].height > rectangles[j + 1].height:
				rectangles[j].x, rectangles[j + 1].x = rectangles[j + 1].x, rectangles[j].x
				rectangles[j], rectangles[j + 1] = rectangles[j + 1], rectangles[j]
				swapped = True

			rectangles[j].unselect()
			rectangles[j + 1].unselect()
			draw_rectangles(rectangles)
			yield

		rectangles[num_rectangles - i - 1].set_sorted()
		draw_rectangles(rectangles)
		yield

		if not swapped:
			for k in range(num_rectangles - i - 1):
				rectangles[k].set_sorted()
			draw_rectangles(rectangles)
			yield
			break

def insertion_sort(rectangles):
	for i in range(1, num_rectangles):
		key = rectangles[i]
		rectangles[i].select()
		draw_rectangles(rectangles)
		yield
		pygame.time.delay(500)		
		j = i - 1

		while j >= 0 and rectangles[j].height > key.height:
			rectangles[j + 1] = rectangles[j]
			rectangles[j + 1].x = offset + (j + 1) * (RECTANGLE_WIDTH + spacing)
			draw_rectangles(rectangles)

			pygame.draw.rect(WINDOW, key.color, (key.x, WINDOW_SIZE - key.height, key.width, key.height))
			font = pygame.font.SysFont('Futura', 25)
			text = font.render(str(key.value), True, BLACK)
			text_rect = text.get_rect(center=(key.x + key.width/2, WINDOW_SIZE - key.height/2))
			WINDOW.blit(text, text_rect)
			pygame.display.update()
			yield
			pygame.time.delay(700)

			rectangles[j + 1].unselect()
			j = j - 1

		rectangles[j + 1] = key
		rectangles[j + 1].x = offset + (j + 1) * (RECTANGLE_WIDTH + spacing)
		draw_rectangles(rectangles)
		yield
		pygame.time.delay(500)
		key.unselect()

		for k in range(i +1):
			rectangles[k].set_sorted()

		draw_rectangles(rectangles)
		yield

	for rect in rectangles:
		rect.set_sorted()
	draw_rectangles(rectangles)
	yield


def display_text(txt, y, size):
	FONT = pygame.font.SysFont('Futura', size)

	text = FONT.render(txt, True, BLACK)
	text_rect = text.get_rect(center = (WINDOW_SIZE/2, y))
	WINDOW.blit(text, text_rect)

def main():
	rectangles = create_rectangles()
	draw_rectangles(rectangles)
	
	sorting_generator = None
	algorithm = None

	run = True
	sorting = False
	while run:
		clock.tick(FPS)
		if sorting:
			try:
				next(sorting_generator)
			except StopIteration:
				sorting = False
		else:
			draw_rectangles(rectangles)
		
		
		display_text('Sorting Algorithm Visualisation:', 30, 40)
		display_text('Press 1 for SELECTION SORT', 70, 30)
		display_text('Press 2 for BUBBLE SORT', 90, 30)
		display_text('Press 3 for INSERTION SORT', 110, 30)
		display_text('Press SPACE to start/pause, R to reset or q to quit.', 130, 30)

		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				run = False

			if event.type == pygame.KEYDOWN:
				if event.key == pygame.K_q:
					run = False
				if event.key == pygame.K_r:
					rectangles = create_rectangles()
					sorting_generator = None
					sorting = False
				if event.key == pygame.K_SPACE and sorting_generator:
					sorting = not sorting
				if event.key == pygame.K_1:
					sorting_generator = selection_sort(rectangles)
					sorting = False
				if event.key == pygame.K_2:
					sorting_generator = bubble_sort(rectangles)
					sorting = False
				if event.key == pygame.K_3:
					sorting_generator = insertion_sort(rectangles)
					sorting = False

		pygame.display.update()

	pygame.quit()

main()