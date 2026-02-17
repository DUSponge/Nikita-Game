import pygame

clock = pygame.time.Clock()
pygame.init()
screen = pygame.display.set_mode((1600, 800))
pygame.display.set_caption("Nikita Game")
icon = pygame.image.load('NikitaGame/images/icon.png')
pygame.display.set_icon(icon)

# Movement:

Nikita_speed = 20
Nikita_x = 0
Nikita_y = 350

walk_left = pygame.image.load('NikitaGame/images/NikitaSprites/NikitaLeft.png')

walk_right = pygame.image.load('NikitaGame/images/NikitaSprites/NikitaRight.png')

walk_down = pygame.image.load('NikitaGame/images/NikitaSprites/NikitaFront.png')

walk_up = pygame.image.load('NikitaGame/images/NikitaSprites/NikitaBack.png')


my_font = pygame.font.Font('NikitaGame/fonts/HelpMe.ttf', 40)
text_surface = my_font.render('Nikita Game', False, 'Red')

current_sprite = walk_down


running = True
while running:
    
    screen.fill((0, 0, 0))
    
    screen.blit(text_surface, (650, 25))

    keys = pygame.key.get_pressed()


    if keys[pygame.K_LEFT]:
        current_sprite = walk_left
        if Nikita_x > 16:
            Nikita_x -= Nikita_speed
    elif keys[pygame.K_RIGHT]:
        current_sprite = walk_right
        if Nikita_x < 1584:
            Nikita_x += Nikita_speed
    elif keys[pygame.K_UP]:
        current_sprite = walk_up
        if Nikita_y > 16:
            Nikita_y -= Nikita_speed
    elif keys[pygame.K_DOWN]:
        current_sprite = walk_down
        if Nikita_y < 768:
            Nikita_y += Nikita_speed

    screen.blit(current_sprite, (Nikita_x, Nikita_y))
    
    pygame.display.update()
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            pygame.quit()

    clock.tick(20)    
    