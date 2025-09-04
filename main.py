import pygame, sys
from settings import *
from map import *
from player import *
from raycasting import *
from object_renderer import *
from sprite_object import *
from object_handler import *
class Game:
    def __init__(self):
        pygame.init()
        pygame.mouse.set_visible(False)
        self.screen = pygame.display.set_mode((1280,720))
        self.clock = pygame.time.Clock()
        self.delta_time = 1
        self.map = Map(self)

        self.player = Player(self)
        self.object_renderer = ObjectRenderer(self)
        self.raycasting = RayCasting(self)

        #self.static_sprite = SpriteObject(self)
        self.object_handler = ObjectHandler(self)
        #self.animated_sprite = AnimatedSprite(self)


    def run(self):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if self.player.break_wall:
                    if event.type == self.player.BreakWall:
                        self.map.world_map.pop(self.player.cur)
                        self.player.break_wall = False


            self.screen.fill("black")


            self.player.update()
            #self.player.draw()
            #self.map.draw()
            self.object_renderer.draw()
            self.raycasting.update()
            #self.static_sprite.update()
            #self.animated_sprite.update()
            self.object_handler.update()
            pygame.display.flip()
            self.delta_time = self.clock.tick(FPS)


if __name__ == "__main__":
    game = Game()
    game.run()
