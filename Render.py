
CHAR_SET = {
    0:(' ','0',),    #Empty
    1:(';','32'),  #Grass
    2:('\u2588','36'),   #Wall
    3:('@','1;93')   #Player
}

def camera_shot(map:list[list[int]],objects:list[tuple[int,int,int]],topL:tuple[int,int],bottomR:tuple[int,int]):
    '''
        Creates a single array that is to be printed to the screen. It combines the map (tile layers) and the objects (things like monsters and players) into a single map:
        This only done between the indexes spesifiend byt the top left (topL) and bottom right (bottomR) coordinates 
    '''
    flat_map = []
    for relative_y in range(bottomR[1]-topL[1]+1):
        flat_map.append([])
        for relative_x in range(bottomR[0]-topL[0]+1):
            true_y = topL[1]+relative_y
            true_x = topL[0]+relative_x
            flat_map[-1].append(map[true_y][true_x])

    for true_x,true_y,id in objects:
        if topL[1] <= true_y <= bottomR[1]:
            if topL[0] <= true_x <= bottomR[0]:
                relative_y = true_y - topL[0]
                relative_x = true_x - topL[0]
                flat_map[relative_y][relative_x] = id
    return flat_map 


def terminal_render(map:list[list[int]],ID_TO_CHAR:dict):
    '''
        Draw the map segment created by camera_shot to the screen.
    '''
    print("\x1b[2J\033[H")
    for row in map:
        for id in row:
            char_data = ID_TO_CHAR[id]
            print(f"\033[{char_data[1]}m{char_data[0]}\033[0m",end='')
        print('\n',end='')


if __name__ == '__main__':
    Test_Sample = [[0,2,2,2,0],[2,1,1,1,2],[2,1,1,1,2],[2,1,1,1,2],[0,2,2,2,0]]
    Objects = [(1,2,3)]
    flat_map = camera_shot(Test_Sample,Objects,(0,0),(4,4))
    terminal_render(flat_map,CHAR_SET)