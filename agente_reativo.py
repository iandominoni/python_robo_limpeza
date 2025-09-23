import random
# from display import Display 


class AgenteReativo:
    def __init__(self, ambiente, verboso=True):
        self.ambiente = ambiente
        self.x = random.randint(0, ambiente.largura - 1)
        self.y = random.randint(0, ambiente.altura - 1)
        self.movimentos = 0
        self.direcao = 'N'
        self.ultimo_bloqueio = None
        self.visitado = {}  # {(x, y): contagem_visitas}
        self.verboso = verboso

    def step(self, show_display=False):
        # if show_display:
            # Display.print_grid(self.env, self.x, self.y, file_path=show_display if isinstance(show_display, str) else None)
        if self.verboso:
            print(f"[INFO] Posição atual: ({self.x}, {self.y}) | Direção: {self.direcao}")

        # Atualiza contador de visitas
        self.visitado[(self.x, self.y)] = self.visitado.get((self.x, self.y), 0) + 1
        visits = self.visitado[(self.x, self.y)]

        if visits > 2:
            if self.verboso:
                print(f"[LOOP DETECTADO] Já visitei ({self.x}, {self.y}) {visits} vezes. Tentando sair com movimento forçado.")
            self._sair_de_loop()
            return

        if self.ambiente.esta_suja(self.x, self.y):
            if self.verboso:
                print("[AÇÃO] Célula está suja. Limpando...")
            self.ambiente.limpar_celula(self.x, self.y)
        else:
            self._mover_com_logica()

        self.movimentos += 1

    def _mover_com_logica(self):
        dx, dy = self._get_delta(self.direcao)
        new_x = self.x + dx
        new_y = self.y + dy

        if self.verboso:
            print(f"[TENTANDO] Mover para {self.direcao} → Nova posição: ({new_x}, {new_y})")

        if self._posicao_valida(new_x, new_y):
            if self.verboso:
                print(f"[SUCESSO] Moveu para {self.direcao}")
            self.x = new_x
            self.y = new_y
            self.ultimo_bloqueio = None
        else:
            if self.verboso:
                print(f"[BLOQUEIO] Bateu na parede indo para {self.direcao}")
            if self.ultimo_bloqueio == self.direcao:
                if self.verboso:
                    print(f"[DECISÃO] Já bloqueado anteriormente para {self.direcao}. Tentando descer...")
                if self._tentar_mover('S'):
                    if self.verboso:
                        print("[SUCESSO] Conseguiu descer!")
                    self.direcao = 'S'
                    self.ultimo_bloqueio = None
                else:
                    if self.verboso:
                        print("[FALHA] Não conseguiu descer. Virando completamente para a esquerda.")
                    self._virar_esquerda_total()
                    if self.verboso:
                        print(f"[NOVA DIREÇÃO] Agora está virado para {self.direcao}")
                    self.ultimo_bloqueio = self.direcao
            else:
                if self.verboso:
                    print(f"[PRIMEIRO BLOQUEIO] Virando completamente para a esquerda.")
                self.ultimo_bloqueio = self.direcao
                self._virar_esquerda_total()
                if self.verboso:
                    print(f"[NOVA DIREÇÃO] Agora está virado para {self.direcao}")

    def _tentar_mover(self, direcao):
        dx, dy = self._get_delta(direcao)
        new_x = self.x + dx
        new_y = self.y + dy
        if self.verboso:
            print(f"[TENTANDO] Tentar mover para {direcao} → ({new_x}, {new_y})")
        if self._posicao_valida(new_x, new_y):
            self.x = new_x
            self.y = new_y
            return True
        return False

    def _sair_de_loop(self):
        """Tenta sair do loop escolhendo a direção menos visitada possível."""
        melhor_direcao = None
        menos_visitas = float('inf')

        # Testa todas as 4 direções
        for _ in range(4):
            dx, dy = self._get_delta(self.direcao)
            new_x = self.x + dx
            new_y = self.y + dy

            if self._posicao_valida(new_x, new_y):
                visitas = self.visitado.get((new_x, new_y), 0)
                if visitas < menos_visitas:
                    menos_visitas = visitas
                    melhor_direcao = self.direcao

            self._virar_esquerda_total()  # Testar próxima direção

        if melhor_direcao is not None:
            # Vira até a melhor direção
            while self.direcao != melhor_direcao:
                self._virar_esquerda_total()
            dx, dy = self._get_delta(self.direcao)
            self.x += dx
            self.y += dy
            if self.verboso:
                print(f"[FORÇANDO SAÍDA INTELIGENTE] Moveu para {self.direcao} → ({self.x}, {self.y})")
        else:
            if self.verboso:
                print("[FORÇANDO SAÍDA INTELIGENTE] Nenhuma direção válida. Permanecendo parado.")

    def _virar_esquerda_total(self):
        self.direcao = {
            'N': 'W',
            'W': 'S',
            'S': 'E',
            'E': 'N'
        }[self.direcao]

    def _get_delta(self, direcao):
        return {
            'N': (0, -1),
            'S': (0, 1),
            'E': (1, 0),
            'W': (-1, 0)
        }[direcao]

    def _posicao_valida(self, x, y):
        return 0 <= x < self.ambiente.largura and 0 <= y < self.ambiente.altura