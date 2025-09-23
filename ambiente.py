import random

class Ambiente:
    def __init__(self, largura, altura, prob_sujeira=0.2):
        self.largura = largura      # Largura do ambiente (número de colunas)
        self.altura = altura    # Altura do ambiente (número de linhas)
        # Gera a grade com sujeira baseada na probabilidade informada
        self.grade = self._gerar_grade(prob_sujeira)

    def _gerar_grade(self, prob_sujeira):
        """
        Cria uma matriz (lista de listas) representando o ambiente,
        onde cada célula tem uma chance de 'prob_sujeira' de estar suja (True).
        """
        return [
            [random.random() < prob_sujeira for _ in range(self.largura)]
            for _ in range(self.altura)
        ]

    def esta_suja(self, x, y):
        """
        Retorna True se a célula (x, y) estiver suja, False caso contrário.
        """
        return self.grade[y][x]



    def limpar_celula(self, x, y):
        """
        Limpa a célula (x, y), marcando como False (sem sujeira).
        """
        self.grade[y][x] = False

    def obter_posicoes_sujas(self):
        """
        Retorna uma lista com as posições (x, y) de todas as células sujas.
        """
        return [
            (x, y)
            for y in range(self.altura)
            for x in range(self.largura)
            if self.grade[y][x]
        ]