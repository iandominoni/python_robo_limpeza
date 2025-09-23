# Projeto Python Robo Limpeza

**Visão Geral**
- **Projeto**: Simulação simples de dois agentes limpadores em um ambiente 2D.
- **Objetivo**: Comparar um agente reativo com um agente orientado a objetivos (busca pela sujeira mais próxima).
- **Linguagem**: Python 3

**Arquivos Principais**
- **`main.py`**: Ponto de entrada da simulação. Cria o ambiente, duplica-o para que ambos os agentes operem em cópias idênticas, executa cada agente chamando `run_agent`, e imprime uma comparação de movimentos e tempo de execução.
  - **`run_agent(agent_class, env)`**: inicializa o agente, executa passos (`agent.step(...)`) enquanto ainda houver células sujas (`env.obter_posicoes_sujas()`), e retorna o número de movimentos do agente e o tempo gasto.
  - Parâmetros ajustáveis (no topo da função `main`): `largura`, `altura` e `prob_sujeira` (probabilidade de cada célula começar suja).

- **`ambiente.py`**: Define a classe `Ambiente`, responsável pelo estado do grid (matriz de células).
  - `__init__(self, largura, altura, prob_sujeira=0.2)`: inicializa `largura`, `altura` e cria `self.grid` chamando `_generate_grid`.
  - `_generate_grid(self, prob_sujeira)`: gera uma lista de listas (altura x largura) de valores booleanos; `True` indica sujeira.
  - `esta_suja(self, x, y)`: retorna `True` se a célula `(x,y)` estiver suja.
  - `limpar_celula(self, x, y)`: marca a célula `(x,y)` como limpa (`False`).
  - `obter_posicoes_sujas(self)`: retorna uma lista de tuplas `(x, y)` com todas as células sujas.

- **`agente_reativo.py`**: Implementa `AgenteReativo`, que toma decisões locais e tem lógica para evitar loops.
  - Atributos principais: posição atual `x, y` (iniciadas aleatoriamente), `direcao` (N/S/E/W), contador `movimentos`, `visitado` (dicionário com contagem de visitas por célula), e `last_blocked_direction`.
  - `step(self, show_display=False)`: comportamento por passo:
    - Incrementa contador de visitas da célula atual.
    - Se a célula estiver suja, chama `env.limpar_celula`.
    - Caso contrário, tenta mover-se na direção atual com `_mover_com_logica()`.
    - Se a mesma célula for visitada > 2 vezes, chama `_sair_de_loop()` para tentar sair do ciclo.
  - Lógica de movimento:
    - `_mover_com_logica()` tenta avançar na `direcao` atual; se encontra parede, tenta alternativas (descer, virar à esquerda etc.).
    - `_sair_de_loop()` escolhe, entre as 4 direções possíveis, aquela com menos visitas para forçar uma saída do ciclo.
    - `_posicao_valida(x,y)` verifica limites do grid.
  - Observações: a posição inicial é aleatória, então execuções diferentes podem ter comportamento distinto.

- **`agente_orientado_objetivo.py`**: Implementa `AgenteOrientadoAObjetivo`.
  - Estratégia: a cada passo, se estiver sobre sujeira, limpa; caso contrário, encontra a sujeira mais próxima (distância de Manhattan) com `_achar_sujeira_mais_proxima()` e dá um passo nessa direção usando `_mover_para`.
  - Começa em `(0,0)` por construção.
  - `is_done()` retorna `True` quando não há mais sujeira no ambiente.

- **`display.py`**: implementação comentada de uma classe `Display` que renderiza o grid com caracteres/unicode e opcionalmente escreve em arquivo. Atualmente está comentada (não em uso), mas mostra como produzir uma saída visual em `saida.txt` ou no console.

**Como executar**
- Executar a simulação (exemplo rápido):

```bash
python3 main.py --largura 20 --altura 10 --prob_sujeira 0.1 --verboso
```

- Parâmetros úteis:
  - `--largura` e `--altura`: dimensões do grid.
  - `--prob_sujeira`: probabilidade inicial de sujeira em cada célula.
  - `--verboso`: ativa prints detalhados durante a execução (padrão: desligado).

**Benchmark**
- Para rodar um benchmark com repetições e salvar resultados:

```bash
python3 bench.py
```

- O benchmark gera `benchmark_results.txt` (resumo em português) e há uma versão traduzida `benchmark_results_ptbr.txt` com os mesmos valores em português.

- **Cadeia de Benchmarks (Pesquisa)**: O script agora executa automaticamente uma cadeia de benchmarks testando vários cenários: grids pequenos (5x5), médios (20x20, 50x50), grandes (100x100), largos (50x10, 100x20), altos (10x50, 20x100) e diferentes probabilidades de sujeira (0.1, 0.2, 0.3, 0.5). Cada cenário inclui largura, altura, probabilidade e número de repetições apropriado.

Exemplo de resultado (arquivo `benchmark_results.txt`):
- Ambiente: `10x5`, `prob_sujeira=0.2`, repeticoes = 3
- Agente Reativo: movimentos (média) = 85,00; desvio padrão populacional = 7,48; tempo médio (s) = 0,0002
- Agente Orientado a Objetivos: movimentos (média) = 36,33; desvio padrão populacional = 8,58; tempo médio (s) = 0,0001

**Documento de Referência (versão descritiva)**

1. Introdução
  - Este documento descreve, de forma detalhada, o projeto "python_robo_limpeza". O objetivo do projeto é oferecer uma base didática para comparar duas estratégias de agentes autônomos responsáveis por limpar um ambiente representado por um grid 2D: um agente reativo (baseado em regras locais) e um agente orientado a objetivos (que busca a sujeira mais próxima). O repositório inclui código Python, um utilitário de benchmark e uma implementação comentada de visualização.

2. Público‑alvo e propósito
  - Público: estudantes e desenvolvedores interessados em agentes simples, algoritmos de busca/escolha de ações e experimentação empírica (benchmarks). O propósito é permitir experimentação rápida, comparação de estratégias e servir como ponto de partida para melhorias (heurísticas, busca A*, otimizações de dados, etc.).

3. Requisitos e ambiente
  - Linguagem: Python 3 (recomenda‑se Python 3.8+).
  - Não há dependências externas em requirements; apenas o interpretador Python padrão.
  - Sistema: testado em Linux (desenvolvimento local).

4. Estrutura do repositório (arquivos-chave)
  - `main.py`: script principal. Cria um `Ambiente`, duplica o estado para permitir comparação justa entre agentes, executa cada agente com `run_agent` e imprime métricas de movimentação e tempo.
  - `ambiente.py`: implementação da classe `Ambiente` que representa o grid e oferece operações para consultar e limpar células sujas.
  - `agente_reativo.py`: implementação do `AgenteReativo`. Segue regras locais (limpar se sujo; mover-se seguindo direção corrente; heurística para escapar de loops quando uma célula é visitada repetidas vezes).
  - `agente_orientado_objetivo.py`: implementação do `AgenteOrientadoAObjetivo`. A cada passo encontra a sujeira mais próxima (distância de Manhattan) e move‑se um passo em direção a ela.
  - `bench.py`: utilitário para executar N repetições do experimento em modo silencioso e gerar estatísticas agregadas (média, desvio padrão, tempo médio).
  - `display.py`: implementação de exibição comentada. Pode ser adaptada para salvar snapshots do grid em arquivo.

5. Como executar
  - Exemplo simples (modo interativo/verbose):

    ```bash
    python3 main.py --largura 20 --altura 10 --prob_sujeira 0.1 --verboso
    ```

    Isso executa os dois agentes em cópias idênticas do ambiente e imprime, no final, movimentos e tempo para cada agente.

  - Rodar benchmark (modo silencioso, gera `benchmark_results.txt`):

    ```bash
    python3 bench.py
    ```

    O benchmark roda o número padrão de repetições (configurado no `bench.py`) e grava um resumo com médias e desvios.

6. Parâmetros importantes
  - `--largura` e `--altura`: dimensões do grid.
  - `--prob_sujeira`: probabilidade inicial de sujeira em cada célula (0.0–1.0).
  - `--verboso`: ativa a saída detalhada dos agentes (útil para debugging, não recomendado para grids muito grandes).

7. Documentação de API (Descrição de classes e métodos)
  - Todas as APIs estão em português brasileiro (PT‑BR). Não há aliases em inglês.

  7.1. Classe `Ambiente` (arquivo: `ambiente.py`)
    - Construtor:
      - `Ambiente(largura, altura, prob_sujeira=0.2)` — cria um grid com as dimensões solicitadas e preenche aleatoriamente sujeira com probabilidade `prob_sujeira`.
    - Métodos:
      - `esta_suja(x, y)`: retorna True se a célula na coluna `x` e linha `y` estiver suja.
      - `limpar_celula(x, y)`: marca a célula como limpa.
      - `obter_posicoes_sujas()`: varre o grid e retorna lista de tuplas `(x,y)` correspondentes às células sujas.

  7.2. Classe `AgenteReativo` (arquivo: `agente_reativo.py`)
    - Construtor:
      - `AgenteReativo(ambiente, verboso=True)` — inicia o agente em posição aleatória dentro do ambiente.
    - Atributos públicos relevantes:
      - `movimentos` — contador de passos executados.
      - `x, y` — posição atual.
      - `direcao` — direção corrente ('N', 'S', 'E', 'W').
    - Método principal:
      - `step(show_display=False)` — realizar um passo de ação: se célula suja -> limpar; caso contrário -> aplicar lógica de movimento.
    - Métodos auxiliares:
      - `_mover_com_logica()` — tenta avançar na direção atual; lida com bloqueios e decisões locais.
      - `_tentar_mover(direcao)` — testa e realiza movimento em `direcao` se válido.
      - `_sair_de_loop()` — heurística para escapar de ciclos baseada em contagem de visitas.
      - `_virar_esquerda_total()` — gira a direção 90° para a esquerda.
      - `_posicao_valida(x,y)` — valida limites do grid.

  7.3. Classe `AgenteOrientadoAObjetivo` (arquivo: `agente_orientado_objetivo.py`)
    - Construtor:
      - `AgenteOrientadoAObjetivo(ambiente, verboso=True)` — inicia o agente em `(0,0)` por padrão.
    - Atributos:
      - `movimentos` — contador de passos.
      - `x, y` — posição atual.
    - Método principal:
      - `step(show_display=False)` — se a célula atual está suja: limpa; senão: encontra a sujeira mais próxima e move‑se um passo na direção dela.
    - Métodos auxiliares:
      - `_achar_sujeira_mais_proxima()` — retorna a posição `(x,y)` da sujeira mais próxima usando distância de Manhattan.
      - `_mover_para(x_alvo, y_alvo)` — realiza um passo unitário em direção ao alvo.
      - `is_done()` — indica se o agente concluiu (não há mais sujeira no ambiente).

8. Interpretação dos resultados (como analisar)
  - Movimentos médios: medida primária de eficiência em termos de quantidade de passos até a limpeza completa. Um valor menor indica mais eficiência no critério de movimentos.
  - Tempo médio: tempo de execução total médio; útil para medir sobrecarga computacional. Atenção: agentes que consultam toda a lista de posições sujas a cada passo (como o orientado a objetivos) podem ter custo por passo maior em grids muito grandes.
  - Desvio padrão: indica variabilidade entre execuções (importante fazer várias repetições com seeds diferentes para confiança estatística).

9. Experimentos sugeridos
  - Variações do `prob_sujeira`: testar 0.05, 0.1, 0.2, 0.5 e observar como a performance relativa muda.
  - Variações do tamanho do grid: 20x10, 50x25, 100x50 (cuidado com tempo de execução e memória).
  - Comparar agentes em ambientes com clusters de sujeira (não uniformemente aleatório) para ver como o orientado se beneficia de alvos agrupados.
  - Medir métricas extras: número de visitas únicas a células, número de limpezas efetivas por unidade de tempo, mapa de calor de visitas (para visualização posterior).

10. Extensões e melhorias possíveis
  - Implementar A* ou BFS para trajetórias entre a posição do agente e a sujeira alvo (em vez de mover passo a passo sem considerar obstáculos explicitamente).
  - Otimizar `obter_posicoes_sujas()` para não varrer o grid inteiro a cada chamada: manter um conjunto/heap atualizado de posições sujas atualizado por `limpar_celula`.
  - Reativar/implementar `Display` para salvar snapshots periódicos (ex.: a cada N passos) em vez de escrever tudo, reduzindo consumo de I/O e memória.
  - Automatizar benchmarks e gerar CSV para análise em planilha ou visualização com Python (matplotlib, pandas).

11. FAQ rápida
  - Posso usar estes agentes como base para um robô real? R: Este código é didático — a simulação é simplificada (sem obstáculos reais, dinâmica simples). Para uso real, seria necessário adaptar sensores, atuadores e modelos de movimento/controle.

12. Contato / créditos
  - Repositório: projeto pessoal.

Apêndice: ajuda rápida de comandos
  - Rodar simulação com parâmetros customizados:

```bash
python3 main.py --largura 50 --altura 20 --prob_sujeira 0.15
```

  - Rodar benchmark com chamadas programáticas (ex.: no REPL):

```python
from bench import benchmark
resumo = benchmark(largura=20, altura=10, prob_sujeira=0.2, repeticoes=50)
print(resumo)
```

