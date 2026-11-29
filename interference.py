"""Grafo de interferência para a alocação de registradores."""

import itertools
import ir as I


def build_interference(cfg, points, ranges):
    # Inicializa cada LR como um vértice (inclusive nós sem adjacências)
    graph = {lr: set() for lr in set(ranges.values())}

    def add_edge(u, v):
        if u != v:
            graph[u].add(v)
            graph[v].add(u)

    # Valores vivos na entrada da função conflitam entre si desde o início
    if cfg.entry is not None and cfg.entry in cfg.blocks:
        entry_vregs = points.before.get(cfg.entry, set())
        entry_lrs = {ranges[cfg.entry, "before", v] for v in entry_vregs}
        for u, v in itertools.combinations(entry_lrs, 2):
            add_edge(u, v)

    # Arestas de conflito por instrução
    for idx, ins in enumerate(cfg.function.instructions):
        # Para Move, a fonte antes da instrução não deve conflitar com o destino
        copy_source_lr = (
            ranges.get((idx, "before", ins.src))
            if isinstance(ins, I.Move)
            else None
        )

        for defined in I.defs(ins):
            def_lr = ranges[idx, "after", defined]

            for alive in points.after.get(idx, ()):
                alive_lr = ranges[idx, "after", alive]

                # Evita laço no próprio nó e ignora a fonte do Move
                if alive_lr != def_lr and alive_lr != copy_source_lr:
                    add_edge(def_lr, alive_lr)

    return graph