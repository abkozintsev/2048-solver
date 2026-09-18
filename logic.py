import random
import copy

SIZE = 4

class GameLogic:
    @staticmethod
    def new_game():
        # Represented as a flat list of length 16
        grid = [0] * (SIZE * SIZE)
        grid = GameLogic.add_tile(grid)
        grid = GameLogic.add_tile(grid)
        return grid

    @staticmethod
    def add_tile(grid):
        new_grid = list(grid) # Faster than deepcopy for 1D lists
        empty_indices = [i for i, val in enumerate(new_grid) if val == 0]
        if empty_indices:
            idx = random.choice(empty_indices)
            new_grid[idx] = 2 if random.random() < 0.9 else 4
        return new_grid

    @staticmethod
    def _slide_and_merge(line):
        """Processes a single list (row or column) shifting to the 'front'."""
        non_zeros = [v for v in line if v != 0]
        new_line = []
        skip = False
        for i in range(len(non_zeros)):
            if skip:
                skip = False
                continue
            if i + 1 < len(non_zeros) and non_zeros[i] == non_zeros[i+1]:
                new_line.append(non_zeros[i] * 2)
                skip = True
            else:
                new_line.append(non_zeros[i])
        
        return new_line + [0] * (SIZE - len(new_line))

    @staticmethod
    def move(grid, direction):
        """
        0: Up, 1: Down, 2: Left, 3: Right
        """
        new_grid = list(grid)
        changed = False
        for i in range(SIZE):
            if direction == 2: # LEFT (Process rows)
                start = i * SIZE
                line = new_grid[start : start + SIZE]
                merged = GameLogic._slide_and_merge(line)
                new_grid[start : start + SIZE] = merged
                
            elif direction == 3: # RIGHT (Process rows reversed)
                start = i * SIZE
                line = new_grid[start : start + SIZE][::-1]
                merged = GameLogic._slide_and_merge(line)[::-1]
                new_grid[start : start + SIZE] = merged
                
            elif direction == 0: # UP (Process columns)
                line = [new_grid[i + r * SIZE] for r in range(SIZE)]
                merged = GameLogic._slide_and_merge(line)
                for r in range(SIZE):
                    new_grid[i + r * SIZE] = merged[r]
                    
            elif direction == 1: # DOWN (Process columns reversed)
                line = [new_grid[i + r * SIZE] for r in range(SIZE)][::-1]
                merged = GameLogic._slide_and_merge(line)[::-1]
                for r in range(SIZE):
                    new_grid[i + r * SIZE] = merged[r]

        if new_grid != grid:
            changed = True
        
        return new_grid, changed
    
    @staticmethod
    def getLegalMoves(grid):
        out = []
        for direction in [0,1,2,3]:
            newGrid, changed = GameLogic.move(grid,direction)
            if changed:
                out.append((newGrid,direction))
        return out
    
    @staticmethod
    def getLegalAdditions(grid,newTile):
        out = []
        for i in range(len(grid)):
            if grid[i] == 0:
                addition = list(grid) #refer to line 17 lmao
                addition[i] = newTile
                out.append(addition)
        return out