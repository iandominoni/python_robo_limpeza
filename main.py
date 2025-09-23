import time
import argparse
from ambiente import Ambiente
from agente_reativo import AgenteReativo
from agente_orientado_objetivo import AgenteOrientadoAObjetivo


def run_agent(agent_class, env, verboso=True):
    agent = agent_class(env, verboso=verboso)
    start_time = time.time()
    while env.obter_posicoes_sujas():
        agent.step()
    end_time = time.time()
    return agent.movimentos, end_time - start_time


def main():
    parser = argparse.ArgumentParser(description='Simulação de robôs limpadores')
    parser.add_argument('--largura', type=int, default=20, help='Largura do ambiente (padrão: 20)')
    parser.add_argument('--altura', type=int, default=10, help='Altura do ambiente (padrão: 10)')
    parser.add_argument('--prob_sujeira', type=float, default=0.2, help='Probabilidade de sujeira por célula (padrão: 0.2)')
    parser.add_argument('--verboso', action='store_true', help='Ativar saída verbosa durante a execução')
    args = parser.parse_args()

    largura, altura = args.largura, args.altura
    prob_sujeira = args.prob_sujeira

    # Criar ambiente igual para os dois agentes
    original_env = Ambiente(largura, altura, prob_sujeira)
    
    import copy
    env_reactive = copy.deepcopy(original_env)
    env_goal = copy.deepcopy(original_env)

    print("Executando agente reativo...")
    reactive_moves, reactive_time = run_agent(AgenteReativo, env_reactive, verboso=args.verboso)

    print("Executando agente orientado a objetivos...")
    goal_moves, goal_time = run_agent(AgenteOrientadoAObjetivo, env_goal, verboso=args.verboso)
    print(f"Ambiente com {len(original_env.obter_posicoes_sujas())} sujeiras")
    print("\n--- Comparação ---")
    print(f"Agente Reativo     | Movimentos: {reactive_moves} | Tempo: {reactive_time:.4f}s")
    print(f"Agente Orientado   | Movimentos: {goal_moves}     | Tempo: {goal_time:.4f}s")


if __name__ == "__main__":
    main()

