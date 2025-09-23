import time
import copy
import statistics
from ambiente import Ambiente
from agente_reativo import AgenteReativo
from agente_orientado_objetivo import AgenteOrientadoAObjetivo


def run_agent(agent_class, env):
    agent = agent_class(env, verboso=False)
    start_time = time.time()
    while env.obter_posicoes_sujas():
        agent.step()
    end_time = time.time()
    return agent.movimentos, end_time - start_time


def benchmark(largura=20, altura=10, prob_sujeira=0.2, repeticoes=10, arquivo_saida='benchmark_results.txt', modo='w'):
    resultados = {
        'movimentos_reativo': [],
        'tempo_reativo': [],
        'movimentos_objetivo': [],
        'tempo_objetivo': []
    }

    for i in range(repeticoes):
        env = Ambiente(largura, altura, prob_sujeira)
        env_reativo = copy.deepcopy(env)
        env_objetivo = copy.deepcopy(env)

        r_movimentos, r_tempo = run_agent(AgenteReativo, env_reativo)
        g_movimentos, g_tempo = run_agent(AgenteOrientadoAObjetivo, env_objetivo)

        resultados['movimentos_reativo'].append(r_movimentos)
        resultados['tempo_reativo'].append(r_tempo)
        resultados['movimentos_objetivo'].append(g_movimentos)
        resultados['tempo_objetivo'].append(g_tempo)

    resumo = {
        'movimentos_reativo_media': statistics.mean(resultados['movimentos_reativo']),
        'movimentos_reativo_desvio': statistics.pstdev(resultados['movimentos_reativo']),
        'tempo_reativo_media': statistics.mean(resultados['tempo_reativo']),
        'movimentos_objetivo_media': statistics.mean(resultados['movimentos_objetivo']),
        'movimentos_objetivo_desvio': statistics.pstdev(resultados['movimentos_objetivo']),
        'tempo_objetivo_media': statistics.mean(resultados['tempo_objetivo']),
    }

    with open(arquivo_saida, modo) as f:
        f.write(f"Benchmark: {largura}x{altura}, prob_sujeira={prob_sujeira}, repeticoes={repeticoes}\n")
        f.write("\n-- Agente Reativo --\n")
        f.write(f"Movimentos (média): {resumo['movimentos_reativo_media']:.2f}\n")
        f.write(f"Movimentos (desvio padrão populacional): {resumo['movimentos_reativo_desvio']:.2f}\n")
        f.write(f"Tempo médio (s): {resumo['tempo_reativo_media']:.4f}\n")
        f.write("\n-- Agente Orientado a Objetivos --\n")
        f.write(f"Movimentos (média): {resumo['movimentos_objetivo_media']:.2f}\n")
        f.write(f"Movimentos (desvio padrão populacional): {resumo['movimentos_objetivo_desvio']:.2f}\n")
        f.write(f"Tempo médio (s): {resumo['tempo_objetivo_media']:.4f}\n")
        f.write("\n" + "="*50 + "\n")

    return resumo


def executar_cadeia_benchmarks(arquivo_saida='benchmark_results.txt'):
    # Cenários de pesquisa: vários tamanhos e probabilidades
    cenarios = [
        # Grids pequenos
        (5, 5, 0.1, 5),
        (5, 5, 0.2, 5),
        (5, 5, 0.3, 5),
        (10, 10, 0.1, 5),
        (10, 10, 0.2, 5),
        (10, 10, 0.3, 5),
        # Grids médios
        (20, 20, 0.1, 5),
        (20, 20, 0.2, 5),
        (20, 20, 0.3, 5),
        (50, 50, 0.1, 3),  # Menos repetições para grids maiores
        (50, 50, 0.2, 3),
        # Grids largos
        (50, 10, 0.1, 5),
        (50, 10, 0.2, 5),
        (100, 20, 0.1, 3),
        (100, 20, 0.2, 3),
        # Grids altos
        (10, 50, 0.1, 5),
        (10, 50, 0.2, 5),
        (20, 100, 0.1, 3),
        (20, 100, 0.2, 3),
        # Grid grande
        (100, 100, 0.1, 2),  # Muito grande, poucas repetições
        (100, 100, 0.2, 2),
        # Probabilidades altas
        (20, 20, 0.5, 5),
        (50, 50, 0.5, 3),
    ]

    with open(arquivo_saida, 'w') as f:
        f.write("CADEIA DE BENCHMARKS - PESQUISA DE CENÁRIOS\n")
        f.write("="*60 + "\n\n")

    for largura, altura, prob, reps in cenarios:
        print(f"Executando benchmark para {largura}x{altura}, prob_sujeira={prob}, repeticoes={reps}...")
        benchmark(largura=largura, altura=altura, prob_sujeira=prob, repeticoes=reps, arquivo_saida=arquivo_saida, modo='a')
        print("Concluído.\n")

    print(f"Cadeia de benchmarks concluída. Resultados salvos em {arquivo_saida}")


if __name__ == '__main__':
    print('Executando cadeia de benchmarks...')
    executar_cadeia_benchmarks()
    print('Cadeia concluída. Resultados salvos em benchmark_results.txt')
