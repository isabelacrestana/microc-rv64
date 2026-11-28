"""Construção do Grafo de Fluxo de Controle (CFG) sobre instruções pseudoRV64."""

from backend_api import BasicBlock, CFG
import ir as I

CONDITIONAL_BRANCHES = (I.Beq, I.Bne, I.Blt, I.Bge, I.Beqz, I.Bnez)
TERMINATORS = CONDITIONAL_BRANCHES + (I.Jump, I.Return)


def build_cfg(function):
    instructions = function.instructions
    if not instructions:
        return CFG(function=function, blocks={}, entry=None)

    total_instructions = len(instructions)

    # Associa cada label ao índice da LabelInstr que o declara
    label_positions = {
        ins.label: pos
        for pos, ins in enumerate(instructions)
        if isinstance(ins, I.LabelInstr)
    }

    # Detecta onde cada bloco básico deve começar
    leader_indices = {0}
    for pos, ins in enumerate(instructions):
        if isinstance(ins, I.LabelInstr):
            leader_indices.add(pos)
        elif isinstance(ins, TERMINATORS):
            if pos + 1 < total_instructions:
                leader_indices.add(pos + 1)

    # Delimita os blocos no intervalo [start, stop)
    sorted_starts = sorted(leader_indices)
    stops = sorted_starts[1:] + [total_instructions]
    blocks = {
        start: BasicBlock(start=start, stop=stop)
        for start, stop in zip(sorted_starts, stops)
    }

    # Conecta o fluxo de execução entre os blocos (sucessores)
    for block_start, block in blocks.items():
        terminator = instructions[block.stop - 1]
        can_fallthrough = block.stop < total_instructions

        if isinstance(terminator, CONDITIONAL_BRANCHES):
            block.successors.add(label_positions[terminator.target])
            if can_fallthrough:
                block.successors.add(block.stop)
        elif isinstance(terminator, I.Jump):
            block.successors.add(label_positions[terminator.target])
        elif not isinstance(terminator, I.Return):
            if can_fallthrough:
                block.successors.add(block.stop)

    # Espelha as conexões para preencher os predecessores de forma consistente
    for source_id, block in blocks.items():
        for target_id in block.successors:
            blocks[target_id].predecessors.add(source_id)

    return CFG(function=function, blocks=blocks, entry=0)