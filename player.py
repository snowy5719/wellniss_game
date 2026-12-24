import pygame
from config import Config
import states

class Player:
    x = 150
    y = 350
    deltaX = 0
    deltaY = 0
    width = 1549
    scale = 2
    velocity = pygame.math.Vector2(0.0, 0.0)
    target = pygame.math.Vector2(0.0, 0.0)
    changedFrame = 0
    stateMgr = None

    def __init__(self, name, state = "idle"):
        self.name = name;
        self.state = state;
        self.config = Config(name)
        self.config.load()
        self.stateMgr = states.StateManager(self)
        self.stateMgr.changeNextState("idle")

    def load(self):
        self.sheet = pygame.image.load(f"res/{self.name}.png").convert()
        self.sheet.set_colorkey((85, 170, 255))
        self.sheet_left = pygame.transform.scale_by(self.sheet, self.scale)
        self.sheet_right = pygame.transform.flip(self.sheet_left, True, False)

    def render(self, renderer, frame):
        if self.velocity.x == 0 and self.velocity.y == 0:
            nextState = 'idle'
            #if self.deltaY < 0:
                #self.deltaY = min(self.deltaY + 2, 0)
                #nextState = 'fall'
        else:
            if self.velocity.normalize().y > 0:
                nextState = 'up'
            if self.velocity.normalize().y < 0:
                nextState = 'down'
            if self.velocity.normalize().x > 0:
                nextState = 'walk'
            if self.velocity.normalize().x < 0:
                nextState = 'back'

        if self.state != nextState:
            self.state = nextState
            self.changedFrame = frame
            self.stateMgr.changeNextState(nextState)

        self.stateMgr.update()
        
        motion = self.config.motions[self.state]
        elapsedFrame = frame - self.changedFrame
        elapsedFrame *= motion.framerate

        if motion.loop == False:
            img = min(int(elapsedFrame), len(motion.images) - 1)
        else:
            img = int(elapsedFrame) % len(motion.images)

        self.deltaX += self.velocity.x * self.scale
        self.deltaY = max(self.deltaY - max(self.velocity.y, 0) * self.scale, -self.target.y)

        renderer.blit(self.sheet_right, (self.x + self.deltaX, self.y + self.deltaY), area=(
                                                  (self.width - motion.images[img][0] - motion.images[img][2]) * self.scale, 
                                                   motion.images[img][1] * self.scale,
                                                   motion.images[img][2] * self.scale,
                                                   motion.images[img][3] * self.scale))
        self.velocity = pygame.math.Vector2(0.0, 0.0)

#pc = Player("Ryu", "idle")
#print(pc.config.motions['idle'].framerate)