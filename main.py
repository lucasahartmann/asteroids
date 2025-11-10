import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
from player import Player

def main():
    print(f"Starting Asteroids! with Pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    clock_thing = pygame.time.Clock()
    dt = 0

    p_strt_x = SCREEN_WIDTH / 2
    p_strt_y = SCREEN_HEIGHT / 2
    player = Player(p_strt_x, p_strt_y)

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        print(type(player))
        player.draw(screen)
        pygame.display.flip()
        clock_thing.tick(60)
        dt = clock_thing.tick(60) / 1000



if __name__ == "__main__":
    main()
