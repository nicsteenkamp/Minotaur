import Render
import tty, termios
import sys
import RB


fd = sys.stdin.fileno()
old_settings = termios.tcgetattr(fd)
tty.setcbreak(fd)

next_instruction = ''

##Dummy Data
CHAR_SET = {
    0:(' ','0',),    #Empty
    1:(';','32'),  #Grass
    2:('\u2588','36'),   #Wall
    3:('@','1;93')   #Player
}
Test_Sample = [[0,2,2,2,0],[2,1,1,1,2],[2,1,1,1,2],[2,1,1,1,2],[0,2,2,2,0]]
Objects = [(1,2,3)]
##Dummy Data

def InputHandler() -> str:
    return sys.stdin.read(1) 

while True:
    #RENDERING + UPDATING (GAME LOGIC)
    if next_instruction == 'x':
        break
    
    flat_map = Render.camera_shot(Test_Sample,Objects,(0,0),(4,4))
    Render.terminal_render(flat_map,CHAR_SET)

    next_instruction = InputHandler()

termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)