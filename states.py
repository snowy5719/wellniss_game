import pygame
import player

class BaseState:
    def __init__(self, pc, name, mgr):
        self.pc = pc
        self.name = name
        self.mgr = mgr

    def init(self):
        pass

    def update(self):
        pass

class Idle(BaseState):
    def update(self):
        return super().update()

class Walk(BaseState):
    pass

class Back(BaseState):
    pass

class Up(BaseState):
    pass

class Down(BaseState):
    pass

class StateManager:
    curState = None
    def __init__(self, pc):
        self.pc = pc

    def update(self):
        if self.curState != None:
            self.curState.update()

    def changeNextState(self, name):
        if self.curState == None or self.curState.name != name:
            self.curState = self.createState(name)
        if self.curState != None:
            self.curState.init()

    def createState(self, name):
        if name == 'walk':
            return Walk(self.pc, name, self)
        if name == 'back':
            return Back(self.pc, name, self)
        if name == 'up':
            return Up(self.pc, name, self)
        if name == 'down':
            return Down(self.pc, name, self)
        return Idle(self.pc, name, self)
    