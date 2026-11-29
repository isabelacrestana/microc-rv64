"""Alocação de registradores por coloração de grafo (Chaitin/Briggs)."""

from backend_api import REGISTERS

def get_residual_degree(node, active_neighbors, working_graph):
        active_neighbors = active_neighbors[node] & working_graph
        return len(active_neighbors)

def allocate(graph, registers=REGISTERS, *, trace=None):
    k = len(registers)

    # Cópia das active_neighborsacências para não alterar o grafo original recebido
    active_neighbors = {}
    for node, neighbors in graph.items():
        active_neighbors[node] = set(neighbors)

    working_graph = set(active_neighbors)
    stack = []

    # 1. Simplify (Remoção iterativa e empilhamento)
    while working_graph:
        # Encontra nós com grau residual menor que k
        low_degree_nodes = []
        for node in working_graph:
            if get_residual_degree(node, active_neighbors, working_graph) < k:
                low_degree_nodes.append(node)

        if low_degree_nodes:
            # Existe nó com grau residual < K (garantia de cor disponível)
            chosen_node = low_degree_nodes[0]
            potential_spill = False
        else:
            # Candidato potencial a spill: escolhe o nó com maior grau residual
            chosen_node = None
            max_degree = -1
            for node in working_graph:
                degree = get_residual_degree(node, active_neighbors, working_graph)
                if degree > max_degree:
                    max_degree = degree
                    chosen_node = node
            potential_spill = True

        # Remove o nó escolhido e atualiza o grau residual dos vizinhos ativos
        working_graph.remove(chosen_node)
        stack.append(chosen_node)

        if trace is not None:
            trace.append((chosen_node, potential_spill))

    # 2. Select (Reinserção na ordem inversa e atribuição de cores)
    allocation = {}
    for node in reversed(stack):
        # Coleta as cores já utilizadas pelos vizinhos no grafo original já coloridos
        used_colors = set()
        for neighbor in graph[node]:
            neighbor_color = allocation.get(neighbor)
            if neighbor_color is not None:
                used_colors.add(neighbor_color)

        # Procura a primeira cor livre no pool de registradores
        assigned_color = None
        for reg in registers:
            if reg not in used_colors:
                assigned_color = reg
                break

        # Define o registrador escolhido ou None (spill real)
        allocation[node] = assigned_color

    return allocation