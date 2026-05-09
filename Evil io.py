import pygame
pygame.init()
screen = pygame.display.set_mode((1000, 800))
pygame.display.set_caption('o98q244rwtyoaweftuo;eSDFOTUOAEWF;AWGRFI;YTAwrfyi;tvewYO8')
clock = pygame.time.Clock()
player = pygame.Rect(200, 200, 50, 50)
player_speed = 5
while True:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit()
    screen.fill((67, 61, 41))
    pygame.draw.rect(screen, (0, 200, 0), player)
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
        player.y -= player_speed
    if keys[pygame.K_s]:
        player.y += player_speed
    if keys[pygame.K_a]:
        player.x -= player_speed
    if keys[pygame.K_d]:
        player.x += player_speed
    pygame.display.update()
    clock.tick(60)
