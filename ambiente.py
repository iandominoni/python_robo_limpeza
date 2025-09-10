import random

class Ambiente:
    def __init__(self, width, height, dirt_probability=0.2):
        self.width = width      # Largura do ambiente (número de colunas)
        self.height = height    # Altura do ambiente (número de linhas)
        # Gera o grid com sujeira baseada na probabilidade informada
        self.grid = self._generate_grid(dirt_probability)

    def _generate_grid(self, dirt_probability):
        """
        Cria uma matriz (lista de listas) representando o ambiente,
        onde cada célula tem uma chance de 'dirt_probability' de estar suja (True).
        """
        return [
            [random.random() < dirt_probability for _ in range(self.width)]
            for _ in range(self.height)
        ]

    def is_dirty(self, x, y):
        """
        Retorna True se a célula (x, y) estiver suja, False caso contrário.
        """
        return self.grid[y][x]

    def clean_cell(self, x, y):
        """
        Limpa a célula (x, y), marcando como False (sem sujeira).
        """
        self.grid[y][x] = False

    def get_dirty_positions(self):
        """
        Retorna uma lista com as posições (x, y) de todas as células sujas.
        """
        return [
            (x, y)
            for y in range(self.height)
            for x in range(self.width)
            if self.grid[y][x]
        ]