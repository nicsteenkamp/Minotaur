import globals

class Entity():
    def __init__(self):
        self.sprite_id = 0
        self.position = [0,0]

    def update(self):
        pass

    def get_draw_data(self):
        return (self.position[0],self.position[1],self.sprite_id)


class HumanPlayer(Entity):
    def __init__(self):
        super().__init__()
        self.sprite_id = 3
        self.health = 10
        self.hunger = 10
        self.inventory = []


    def draw_health_hunger_bar(self):
        print('\u2552'+'\u2550'*(globals.terminal_width-2)+'\u2555\n\u2502',end='')
        print('\033[91;1m',end='')
        print('HEALTH: '+'\u2588'*2*self.health+'\033[0m'+' '*(globals.terminal_width-30+(20-self.health*2))+'\u2502\n\u2502',end='')
        print('\033[33;1m',end='')
        print('HUNGER: '+'\u2588'*2*self.hunger+' '*(globals.terminal_width-30+(20-self.hunger*2))+'\033[0m'+'\u2502')
        print('\u2558'+'\u2550'*(globals.terminal_width-2)+'\u255B')
