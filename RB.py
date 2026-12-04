import random
import numpy as np

class RecursiveBacktracking:
    def __init__(self, size):
        # self.grid = np.zeros(self.size) # 0 = not explored yet | 1 = chamber | 2 = up | 3 = right | 4 = down | 5 = left
        # self.grid = np.array([np.array([5, 5, 5, 5, 5, 5, 5, 5, 5, 2]),
        #                      np.array([5, 5, 5, 5, 5, 5, 5, 5, 5, 2]),
        #                      np.array([5, 5, 5, 5, 5, 5, 5, 5, 5, 2]),
        #                      np.array([5, 5, 5, 5, 5, 5, 5, 5, 5, 2]),
        #                      np.array([5, 5, 5, 5, 5, 5, 5, 5, 5, 2]),
        #                      np.array([5, 5, 5, 5, 5, 5, 5, 5, 5, 2]),
        #                      np.array([5, 5, 5, 5, 5, 5, 5, 5, 5, 2]),
        #                      np.array([5, 5, 5, 5, 5, 5, 5, 5, 5, 2]),
        #                      np.array([5, 5, 5, 5, 5, 5, 5, 5, 5, 2]),
        #                      np.array([5, 5, 5, 5, 5, 5, 5, 5, 5, 2])])

        self.grid = np.array([np.array([3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 4]),
                            np.array([3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 4]),
                            np.array([3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 4]),
                            np.array([3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 4]),
                            np.array([3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 4]),
                            np.array([3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 4]),
                            np.array([3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 4]),
                            np.array([3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 4]),
                            np.array([3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 4]),
                            np.array([3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 4])])
        
        self.size = [len(self.grid[0]), len(self.grid)]
    def render_grid(self): # If you change this I will remove you from you motal existance!
        with np.printoptions(threshold=np.inf):
            print(self.grid)

        print(" " + "__ " * self.size[0])
        for y in range(self.size[1]):
            print("|", end="")
            for x in range(self.size[0]):
                #-CHECK THE VERTICAL-#
                if self.grid[y][x] == 4: # Down
                    print("  ", end="")
                elif y+1 != self.size[1]:
                    if self.grid[y+1][x] == 2: # Up
                        print("  ", end="")
                    else:
                        print("__", end="")
                elif y+1 == self.size[1]:
                    print("__", end="")

                #-CHECK THE HORISONTAL-#
                if self.grid[y][x] == 3: # Left
                    print(" ", end="")
                elif x+1 != self.size[0]:
                    if self.grid[y][x+1] == 5: # Right
                        print(" ", end="")
                    else:
                        print("|", end="")
                elif x+1 == self.size[0]:
                    print("|", end="")

                #-CHECK FOR EMPTY SPACE-#
                # if (x+1 != self.size[0]) and (y+1 != self.size[1]):
                #     if self.grid[y][x] == 1:
                #         print("   ", end="")
                
            print("")

    # def input_chambers(self):
    #     for i in range(random.randint(1, 1)):
    #         chamberSize = [random.randint(3, 5), random.randint(3, 5)]
    #         pos = [random.randint(chamberSize[0], self.size[0]) - chamberSize[0] - 1, 
    #             random.randint(chamberSize[1], self.size[1]) - chamberSize[1] - 1]

    #         print("Pos: " + str(pos))
    #         print("Chamber size: " + str(chamberSize))

    #         for y in range(chamberSize[1]):
    #             for x in range(chamberSize[0]):
    #                 if x == chamberSize[0]:
    #                     self.grid[x + pos[0]][y + pos[1]] = 
    #                 else:
    #                     self.grid[x + pos[0]][y + pos[1]] = 1