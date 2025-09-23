import math
# from display import Display 

class AgenteOrientadoAObjetivo:
    """
    Agente que se move em direção à célula suja mais próxima e a limpa.
    """
    def __init__(self, ambiente, verboso=True):
        self.ambiente = ambiente
        self.x = 0
        self.y = 0
        self.movimentos = 0
        self.verboso = verboso

    def step(self, show_display=False):
        # if show_display:
        #     Display.print_grid(self.env, self.x, self.y, file_path=show_display if isinstance(show_display, str) else None)

        if self.ambiente.esta_suja(self.x, self.y):
            if self.verboso:
                pass
            self.ambiente.limpar_celula(self.x, self.y)
        else:
            alvo = self._achar_sujeira_mais_proxima()
            if alvo and (self.x, self.y) != alvo:
                self._mover_para(*alvo)
        self.movimentos += 1

    def _achar_sujeira_mais_proxima(self):
        """
        Retorna a posição da célula suja mais próxima usando distância de Manhattan.
        """
        dirt_positions = self.ambiente.obter_posicoes_sujas()
        if not dirt_positions:
            return None
        return min(dirt_positions, key=lambda pos: abs(pos[0] - self.x) + abs(pos[1] - self.y))

    def _mover_para(self, target_x, target_y):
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
        return not self.ambiente.obter_posicoes_sujas()
