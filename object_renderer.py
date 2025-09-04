import pygame as pg
from settings import *
class ObjectRenderer:
    def __init__(self, game):
        self.game = game
        self.screen = game.screen
        self.wall_textures = self.load_wall_texture()
        self.sky_image = self.get_texture("sky.png",(WIDTH, HALF_HEIGHT))
        self.sky_offset = 0
    def draw(self):
        self.background()
        self.render_game_objects()
    def background(self):
        self.sky_offset = (self.sky_offset + 4.0 * self.game.player.rel + 2) % WIDTH
        self.screen.blit(self.sky_image,(-self.sky_offset,0))
        self.screen.blit(self.sky_image,(-self.sky_offset + WIDTH,0))
    def render_game_objects(self):
        list_objects = sorted(self.game.raycasting.objects_to_render, key=lambda t: t[0], reverse=True)
        for depth, image, pos in list_objects:
            self.screen.blit(image, pos)

    @staticmethod
    def get_texture(path, res=(TEXTURE_SIZE, TEXTURE_SIZE)):
        texture = pg.image.load(path).convert_alpha()
        return pg.transform.scale(texture, res)
    def load_wall_texture(self):
        return {
            1: self.get_texture("1.png"),
            2: self.get_texture("2.png"),
            3: self.get_texture("3.png"),
            4: self.get_texture("4.png"),
            5: self.get_texture("5.png")

        }