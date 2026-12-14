import pygame

pygame.init()

screen = pygame.display.set_mode((600,500))

clock = pygame.time.Clock()
start_button = pygame.Rect(50, 50, 200, 50)
frame = pygame.Rect(80,80 , 400, 100  )
clicks = 0 
button_colour = pygame.Color("#ff007f")
frame_colour = pygame.Color("#2d0a42")
border_colour = "#ff007f"
font = pygame.font.SysFont(None, 40)

start_button.midbottom = (screen.get_width() // 2 , screen.get_height() -  60 )


while True:
    # Process player inputs.
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit

    # Do logical updates here.
    # ...

    screen.fill("purple")  # Fill the display with a solid color.3
    pygame.draw.rect(screen, button_colour, start_button, border_radius=10)
    text = font.render("Start Game!", True, "#ffffff")
    text_rect = text.get_rect(center = start_button.center)
    screen.blit(text, text_rect)

    pygame.draw.rect(screen, frame_colour, frame,  border_radius=5, )
    text2 = font.render("🏎️ GRID RACING 🏁", True, "#00f2ff")
    text2_rect = text.get_rect(center = frame.center)
    screen.blit(text2, text2_rect )

















































    pygame.display.flip()

    