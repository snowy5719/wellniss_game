import pygame
from config import Config

class Player:
    x = 150
    y = 350
    velocity = pygame.math.Vector2(0.0, 0.0)
    scale = 2
    def __init__(self, name, state):
        self.name = name;
        self.state = state;
        self.config = Config(name)
        self.config.load()

    def load(self):
        self.sheet_left = pygame.image.load(f"res/{self.name}.png").convert()        
        self.sheet_left.set_colorkey((85, 170, 255))
        self.sheet_right = pygame.transform.flip(self.sheet_left, True, False)
        self.sheet_test = pygame.transform.scale_by(self.sheet_right, self.scale)

    def render(self, renderer, frame):
        if self.velocity.length() == 0.0:
            self.state = 'idle'
        elif self.velocity.normalize().x > 0:
            self.state = 'walk'
        elif self.velocity.normalize().x < 0.0:
            self.state = 'back'

        frame *= self.config.motions[self.state].framerate
        img = int(frame) % len(self.config.motions[self.state].images)
        self.x += self.velocity.x * self.scale
        renderer.blit(self.sheet_test, (self.x, self.y), area=((1549 - self.config.motions[self.state].images[img][0] - self.config.motions[self.state].images[img][2]) * self.scale, 
                                                   self.config.motions[self.state].images[img][1] * self.scale,
                                                   self.config.motions[self.state].images[img][2] * self.scale,
                                                   self.config.motions[self.state].images[img][3] * self.scale))
        self.velocity = pygame.math.Vector2(0.0, 0.0)

#pc = Player("Ryu", "idle")
#print(pc.config.motions['idle'].framerate)