import random
from display import Display 


class AgenteReativo:
    def __init__(self, env):
        self.env = env
        self.x = random.randint(0, env.width - 1)
        self.y = random.randint(0, env.height - 1)
        self.moves = 0
        self.direction = 'N'
        self.last_blocked_direction = None
        self.visited = {}  # {(x, y): visit_count}

    def step(self, show_display=False):
        if show_display:
            Display.print_grid(self.env, self.x, self.y, file_path=show_display if isinstance(show_display, str) else None)

        print(f"[INFO] Posição atual: ({self.x}, {self.y}) | Direção: {self.direction}")

        # Atualiza contador de visitas
        self.visited[(self.x, self.y)] = self.visited.get((self.x, self.y), 0) + 1
        visits = self.visited[(self.x, self.y)]

        if visits > 2:
            print(f"[LOOP DETECTADO] Já visitei ({self.x}, {self.y}) {visits} vezes. Tentando sair com movimento forçado.")
            self._break_loop()
            return
        if self.env.is_dirty(self.x, self.y):
            print("[AÇÃO] Célula está suja. Limpando...")
            self.env.clean_cell(self.x, self.y)
        else:
            self._move_with_logic()

        self.moves += 1

    def _move_with_logic(self):
        dx, dy = self._get_delta(self.direction)
        new_x = self.x + dx
        new_y = self.y + dy

        print(f"[TENTANDO] Mover para {self.direction} → Nova posição: ({new_x}, {new_y})")

        if self._is_valid_position(new_x, new_y):
            print(f"[SUCESSO] Moveu para {self.direction}")
            self.x = new_x
            self.y = new_y
            self.last_blocked_direction = None
        else:
            print(f"[BLOQUEIO] Bateu na parede indo para {self.direction}")
            if self.last_blocked_direction == self.direction:
                print(f"[DECISÃO] Já bloqueado anteriormente para {self.direction}. Tentando descer...")
                if self._try_move('S'):
                    print("[SUCESSO] Conseguiu descer!")
                    self.direction = 'S'
                    self.last_blocked_direction = None
                else:
                    print("[FALHA] Não conseguiu descer. Virando completamente para a esquerda.")
                    self._turn_left_full()
                    print(f"[NOVA DIREÇÃO] Agora está virado para {self.direction}")
                    self.last_blocked_direction = self.direction
            else:
                print(f"[PRIMEIRO BLOQUEIO] Virando completamente para a esquerda.")
                self.last_blocked_direction = self.direction
                self._turn_left_full()
                print(f"[NOVA DIREÇÃO] Agora está virado para {self.direction}")

    def _try_move(self, direction):
        dx, dy = self._get_delta(direction)
        new_x = self.x + dx
        new_y = self.y + dy
        print(f"[TENTANDO] Tentar mover para {direction} → ({new_x}, {new_y})")
        if self._is_valid_position(new_x, new_y):
            self.x = new_x
            self.y = new_y
            return True
        return False
    def _break_loop(self):
        """Tenta sair do loop escolhendo a direção menos visitada possível."""
        best_direction = None
        least_visits = float('inf')

        # Testa todas as 4 direções
        for _ in range(4):
            dx, dy = self._get_delta(self.direction)
            new_x = self.x + dx
            new_y = self.y + dy

            if self._is_valid_position(new_x, new_y):
                visits = self.visited.get((new_x, new_y), 0)
                if visits < least_visits:
                    least_visits = visits
                    best_direction = self.direction

            self._turn_left_full()  # Testar próxima direção

        if best_direction is not None:
            # Vira até a melhor direção
            while self.direction != best_direction:
                self._turn_left_full()
            dx, dy = self._get_delta(self.direction)
            self.x += dx
            self.y += dy
            print(f"[FORÇANDO SAÍDA INTELIGENTE] Moveu para {self.direction} → ({self.x}, {self.y})")
        else:
            print("[FORÇANDO SAÍDA INTELIGENTE] Nenhuma direção válida. Permanecendo parado.")
    def _turn_left_full(self):
        self.direction = {
            'N': 'W',
            'W': 'S',
            'S': 'E',
            'E': 'N'
        }[self.direction]

    def _get_delta(self, direction):
        return {
            'N': (0, -1),
            'S': (0, 1),
            'E': (1, 0),
            'W': (-1, 0)
        }[direction]

    def _is_valid_position(self, x, y):
        return 0 <= x < self.env.width and 0 <= y < self.env.height