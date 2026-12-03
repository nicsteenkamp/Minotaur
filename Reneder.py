

CHAR_SET = {
    0:(' ','0',),    #Empty
    1:(';','32'),  #Grass
    2:('\u2588','36'),   #Wall
    3:('@','1;93')   #Player
}

def flatten(map:list[list[int]],objects:list[tuple[int,int,int]]):
    flat_map = []
    for row in map:
        flat_map.append([])
        for item in row:
            flat_map[-1].append(item)
    for x,y,id in objects:
        flat_map[y][x] = id
    return flat_map 
    

def terminal_render(map:list[list[int]],ID_TO_CHAR:dict):
    print("\x1b[2J\033[H")
    for row in map:
        for id in row:
            char_data = ID_TO_CHAR[id]
            print(f"\033[{char_data[1]}m{char_data[0]}\033[0m",end='')
        print('\n',end='')


if __name__ == '__main__':
    Test_Sample = [[0,2,2,2,0],[2,1,1,1,2],[2,1,1,1,2],[2,1,1,1,2],[0,2,2,2,0]]
    Objects = [(1,2,3)]
    flat_map = flatten(Test_Sample,Objects)
    terminal_render(flat_map,CHAR_SET)