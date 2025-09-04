import pygame
import math
from settings import *

class Player():
    def __init__(self, game):
        self.game = game
        self.x, self.y = PLAYER_POS
        self.angle = PLAYER_ANGLE
        self.world_map = game.map.world_map

        self.break_wall = False
        self.BreakWall = 0
        self.cur = self.map_pos

    def movement(self):
        sin_a = math.sin(self.angle)
        cos_a = math.cos(self.angle)
        dx, dy = 0,0
        speed = PLAYER_SPEED * self.game.delta_time
        speed_sin = speed * sin_a
        speed_cos = speed * cos_a
        wall_distance = 2
        wall_x = self.x + wall_distance * math.cos(self.angle)
        wall_y = self.y + wall_distance * math.sin(self.angle)
        keys = pygame.key.get_pressed()

        if keys[pygame.K_w]:
            dx += speed_cos
            dy += speed_sin
        if keys[pygame.K_s]:
            dx += -speed_cos
            dy += -speed_sin
        if keys[pygame.K_a]:
            dx += speed_sin
            dy += -speed_cos
        if keys[pygame.K_d]:
            dx += -speed_sin
            dy += speed_cos
        if keys[pygame.K_p]:
            self.break_wall = True
            pos = int(wall_x), int(wall_y)

            self.world_map[pos] = 1
            self.cur = pos
            self.BreakWall = pygame.USEREVENT + 1
            pygame.time.set_timer(self.BreakWall, 1000)






        self.check_wall_collision(dx, dy)
        # if keys[pygame.K_LEFT]:
        #     self.angle -= PLAYER_ROT_SPEED * self.game.delta_time
        # if keys[pygame.K_RIGHT]:
        #     self.angle += PLAYER_ROT_SPEED * self.game.delta_time
        self.angle %= math.tau

    def wall_collision(self,x, y):
        return (x, y) not in self.game.map.world_map
    def check_wall_collision(self,dx,dy):
        scale = PLAYER_SIZE_SCALE / self.game.delta_time
        if self.wall_collision(int(self.x + dx * scale), int(self.y)):
            self.x += dx
        if self.wall_collision(int(self.x), int(self.y + dy * scale)):
            self.y += dy
        if self.map_pos in self.world_map:
            self.x += 0.003
            self.y += 0.003



    def draw(self):
        #pygame.draw.line(self.game.screen, 'yellow', (self.x * 100, self.y * 100),
                     #(self.x * 100 + WIDTH * math.cos(self.angle),
                      #self.y * 100 + WIDTH * math.sin(self.angle)), 2)
        pygame.draw.circle(self.game.screen, 'green', (self.x * 100, self.y * 100), 15)
    def mouse_control(self):
        mx, my = pygame.mouse.get_pos()
        if mx < 100 or mx > 1000:
            pygame.mouse.set_pos([HALF_WIDTH,HALF_HEIGHT])
        self.rel = pygame.mouse.get_rel()[0]
        self.rel = max(-40,min(40,self.rel))
        self.angle += self.rel * MOUSE_SENSITIVITY * self.game.delta_time


    def update(self):
        self.movement()
        self.mouse_control()
    @property
    def pos(self):
        return self.x, self.y
    @property
    def map_pos(self):
        return int(self.x), int(self.y)
