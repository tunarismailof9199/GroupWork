import pygame,sys
from game import Game

pygame.init()

SCREEN_EN = 750
SCREEN_UZ = 700

COLOR = (31,69,72)

screen = pygame.display.set_mode((SCREEN_EN,SCREEN_UZ))
pygame.display.set_caption("SPACE INVADERS")


clock = pygame.time.Clock()

game = Game(SCREEN_EN , SCREEN_UZ)
SHOOT_LASER = pygame.USEREVENT
pygame.time.set_timer(SHOOT_LASER, 300 )


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == SHOOT_LASER:
            game.alien_shoot_lasers()

    #Update
    game.spaceship_group.update()
    game.move_aliens()
    game.alien_lasers_group.update()
    game.check_for_collisions()

    
    
    #Drawing
            
    screen.fill(COLOR)
    game.spaceship_group.draw(screen)
    game.spaceship_group.sprite.lasers_group.draw(screen)
    game.aliens_group.draw(screen)
    game.alien_lasers_group.draw(screen)


                
    pygame.display.update()
    clock.tick(60)
