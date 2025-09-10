import math
from display import Display 

class AgenteOrientadoAObjetivo:
    """
    Agente que se move em direção à célula suja mais próxima e a limpa.
    """
    def __init__(self, env):
        self.env = env
        self.x = 0
        self.y = 0
        self.moves = 0

    def step(self, show_display=False):
        if show_display:
            Display.print_grid(self.env, self.x, self.y, file_path=show_display if isinstance(show_display, str) else None)

        if self.env.is_dirty(self.x, self.y):
            self.env.clean_cell(self.x, self.y)
        else:
            target = self._find_nearest_dirt()
            if target and (self.x, self.y) != target:
                self._move_towards(*target)
        self.moves += 1

    def _find_nearest_dirt(self):
        """
        Retorna a posição da célula suja mais próxima usando distância de Manhattan.
        """
        dirt_positions = self.env.get_dirty_positions()
        if not dirt_positions:
            return None
        return min(dirt_positions, key=lambda pos: abs(pos[0] - self.x) + abs(pos[1] - self.y))

    def _move_towards(self, target_x, target_y):
        """
        Move o agente um passo na direção do alvo.
        """
        if self.x != target_x:
            self.x += 1 if target_x > self.x else -1
        elif self.y != target_y:
            self.y += 1 if target_y > self.y else -1

    def is_done(self):
        """
        Retorna True se não há mais sujeira no ambiente.
        """
        return not self.env.get_dirty_positions()
