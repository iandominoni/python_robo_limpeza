import time
from ambiente import Ambiente
from agente_reativo import AgenteReativo
from agente_orientado_objetivo import AgenteOrientadoAObjetivo

def run_agent(agent_class, env):
    agent = agent_class(env)
    start_time = time.time()
    while env.get_dirty_positions():
        agent.step(show_display='saida.txt')
    end_time = time.time()
    return agent.moves, end_time - start_time

def main():
    width, height = 20,20
    dirt_probability = 0.01 

    # Criar ambiente igual para os dois agentes
    original_env = Ambiente(width, height, dirt_probability)
    
    import copy
    env_reactive = copy.deepcopy(original_env)
    env_goal = copy.deepcopy(original_env)

    print("Executando agente reativo...")
    reactive_moves, reactive_time = run_agent(AgenteReativo, env_reactive)

    print("Executando agente orientado a objetivos...")
    goal_moves, goal_time = run_agent(AgenteOrientadoAObjetivo, env_goal)
    print(f"Ambiente com {len(original_env.get_dirty_positions())} sujeiras")
    print("\n--- Comparação ---")
    print(f"Agente Reativo     | Movimentos: {reactive_moves} | Tempo: {reactive_time:.4f}s")
    print(f"Agente Orientado   | Movimentos: {goal_moves}     | Tempo: {goal_time:.4f}s")


if __name__ == "__main__":
    main()

