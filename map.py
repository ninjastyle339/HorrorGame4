import pygame
_ = False
mini_map = [
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, _, _, _, _, _, _, _, _, _, _, _, _, _, _, 1],
    [1, _, _, 1, 1, 1, 1, _, _, _, 1, 1, 1, _, _, 1],
    [1, _, _, _, _, _, 2, _, _, _, _, _, 1, _, _, 1],
    [1, _, _, _, _, _, 3, _, _, _, _, _, 1, _, _, 1],
    [1, _, _, 1, 1, 1, 1, _, _, _, _, _, _, _, _, 1],
    [1, _, _, _, _, _, _, _, _, _, _, _, _, _, _, 1],
    [1, _, _, _, 1, _, _, _, 1, _, _, _, _, _, _, 1],
    [1, _, _, _, 1, _, _, _, 1, _, _, _, _, _, _, 1],
[1, _, _, _, 1, _, _, _, 1, _, _, _, _, _, _, 1],
[1, _, _, _, 1, _, _, _, 1, _, _, _, _, _, _, 1],
[1, _, _, _, 1, _, _, _, 1, _, _, _, _, _, _, 1],
[1, _, _, _, 1, _, _, _, 1, _, _, _, _, _, _, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]]

class Map:
    def __init__(self, game):
        self.game = game
        self.world_map = {}
        self.mini_map = mini_map
        self.get_map()

    def get_map(self):
        for j,row in enumerate(self.mini_map):
            for i,col in enumerate(row):
                if col:
                    self.world_map[(i,j)] = col
    def draw(self):
        [pygame.draw.rect(self.game.screen,"dark gray",(pos[0] * 100,pos[1] * 100,100,100),1)
        for pos in self.world_map]