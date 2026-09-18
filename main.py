import pygame
import copy
from logic import GameLogic
from solver import Solver
from visualizer import Visualizer

class Controller:
    def __init__(self):
        self.viz = Visualizer()
        self.reset_game()
        self.paused = False
        self.auto = 0 
        self.clock = pygame.time.Clock()

    def reset_game(self):
        self.grid = GameLogic.new_game()
        self.history = [copy.deepcopy(self.grid)]
        self.idx = 0
        self.auto = 0

    def handle_move(self, direction):
        if direction is None: return
        new_grid, changed = GameLogic.move(self.history[self.idx], direction)
        if changed:
            self.history = self.history[:self.idx + 1]
            self.grid = GameLogic.add_tile(new_grid)
            self.history.append(copy.deepcopy(self.grid))
            self.idx += 1

    def test(self,trials=100):
        for _ in range(trials):
            self.reset_game()
            start = pygame.time.get_ticks()
            self.auto = 1
            while self.auto:
                move = Solver.recursiveGetBestMove(self.history[self.idx],2)
                if move is not None: self.handle_move(move)
                else: self.auto = 0
            runTime = pygame.time.get_ticks()-start; 
            finalScore = max(self.history[self.idx])
            with open("results.out","a") as f:
                f.write(f"{finalScore} {runTime} {self.idx}\n")
        auto = 0
    def run(self):
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT: running = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE: self.paused = not self.paused
                    if event.key == pygame.K_r: self.reset_game()
                    if event.key == pygame.K_t: self.test()
                    keys = {pygame.K_UP: 0, pygame.K_DOWN: 1, pygame.K_LEFT: 2, pygame.K_RIGHT: 3}
                    if event.key in keys: self.handle_move(keys[event.key])
                    if event.key == pygame.K_a: self.handle_move(Solver.recursiveGetBestMove(self.history[self.idx],5));
                    if event.key == pygame.K_f: self.auto = 1
                    if event.key == pygame.K_b: self.idx -= 1

            if not self.paused:
                if self.auto == 1:
                    move = Solver.recursiveGetBestMove(self.history[self.idx],3)
                    if move is not None: self.handle_move(move)
                    else: self.auto = 0 
                        
                            

            self.viz.draw(self.history[self.idx], self.idx, self.paused, self.auto)
            self.clock.tick(1000 if self.auto != 0 else 60)
        pygame.quit()

if __name__ == "__main__":
    Controller().run()