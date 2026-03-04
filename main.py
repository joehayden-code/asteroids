import pygame
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state
from player import Player

def main():
    print("Starting Asteroids with pygame version: 2.6.1")
    print("Screen width:", SCREEN_WIDTH)
    print("Screen height:", SCREEN_HEIGHT)
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    game_clock = pygame.time.Clock()
    dt = 0
    player1 = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        player1.draw(screen)
        game_clock.tick(60)
        dt = game_clock.get_time() / 1000
        player1.update(dt)
        screen.fill("black")
        player1.draw(screen)
        pygame.display.flip()



if __name__ == "__main__":
    main()
