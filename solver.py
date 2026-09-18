from logic import GameLogic
from collections import defaultdict
import heapq

class Cache:
    def __init__(self):
        self.boardCache = {}
        self.lookCache = {}
        self.evalCache = {}
        

class Solver:
    @staticmethod
    def lookAhead(board,depth=3):
        nextLayer = []
        currentLayer = [(board, [])]
        for d in range(depth):
            for currBoard, history in currentLayer:
                moves = GameLogic.getLegalMoves(currBoard)
                for newBoard,move in moves:
                    for newAddition in GameLogic.getLegalAdditions(newBoard,2):
                        nextLayer.append((newAddition,history+[move]))
            currentLayer = list(nextLayer)
            nextLayer = []
        return currentLayer

    #returns best move and its eval
    @staticmethod
    def evalRecursive(board,depth=2,cache=Cache()):
        if depth == 0:
            return (None, Solver.heuristic(board))
        else:
            moveVals = [-1,-1,-1,-1]
            outVals = [[],[],[],[]]
            for newBoard,move in GameLogic.getLegalMoves(board):
                for nAddition in GameLogic.getLegalAdditions(newBoard,2):
                    newAddition = tuple(nAddition)
                    if not newAddition in cache.evalCache.keys():
                        cache.evalCache[newAddition] = Solver.evalRecursive(newAddition,depth-1,cache)[1]
                    outVals[move].append(cache.evalCache[newAddition])
            for move in range(4):
                if len(outVals[move]):
                    moveVals[move] = sum(outVals[move])/len(outVals[move])
            if max(moveVals) == -1:
                return (None,-1)
            return((moveVals.index(max(moveVals)),max(moveVals)))
    
    @staticmethod
    def recursiveGetBestMove(board,d=3):
        return(Solver.evalRecursive(board,depth=d)[0])

    # @staticmethod
    # def futureMoves(depth):
    #     possibleMoves = [[0],[1],[2],[3]]
    #     for _ in range(depth-1):
    #         nextMoves = []
    #         for currMove in range(4):
    #             for prevMoves in possibleMoves:
    #                 nextMoves.append(prevMoves + [currMove])
    #         possibleMoves = list(nextMoves)
    #     return possibleMoves
    
    @staticmethod
    def heuristic(board):
        # emptiness heuristic
        # return board.count(0)
        
        #sum of n largest
        # n = 3
        # scores = []
        # for item in board:
        #     heapq.heappush(scores, -1 * item)
        # out = 0
        # for _ in range(n):
        #     tile = heapq.heappop(scores)
        #     out += tile
        # return out
        
        #sum of board
        # return(sum(board))
        
        #https://cs229.stanford.edu/proj2016/report/NieHouAn-AIPlays2048-report.pdf stolen diagonal matrix
        # return(board[0] * 4 ** 6 + (board[1]+board[4]) * 4 ** 5 + (board[2] + board[5] + board[8]) * 4 ** 4 + (board[3] + board[6] + board[9] + board[12]) * 4 ** 3 + (board[7] + board[10] + board[13]) * 4 ** 2 + (board[11] + board[14]) * 4 + board[15])
        
        # https://cs229.stanford.edu/proj2016/report/NieHouAn-AIPlays2048-report.pdf stolen snake matrix
        weights = [4**15,4**14,4**13,4**12,4**8,4**9,4**10,4**11,4**7,4**6,4**5,4**4,1,4,4**2,4**3]
        out = 0
        for i in range(16):
            out += weights[i] * board[i]
        return out
    
    @staticmethod
    def getBestMove(board,depth=3):
        possibleBoards = Solver.lookAhead(board,depth)
        moveValues = defaultdict(int)
        moveCounts = defaultdict(int)
        for board, history in possibleBoards:
            unListory = tuple(history)
            h = Solver.heuristic(board)
            moveValues[unListory] += h
            moveCounts[unListory] += 1
        EVs = []
        for move in moveValues.keys():
            EVs.append((moveValues[move]/moveCounts[move],move))
        if len(EVs):
            return(max(EVs)[1][0])
        return None