import ir

"""Construa os LRs globais da função. Consulte ENUNCIADO.pdf."""

def build_live_ranges(cfg, points):

    instruction = cfg.function.instructions

    if len(instruction) == 0:
        return {}

    parent = {}
    all_program_points = []
    visited_points = set()

    for i, ins in enumerate(instruction):
        for v in points.before[i]:
            point = (i, "before", v)
            make_set(parent, point)

            if point not in visited_points:
                visited_points.add(point)
                all_program_points.append(point)

        for v in points.after[i]:
            point = (i, "after", v)
            make_set(parent, point)

            if point not in visited_points:
                visited_points.add(point)
                all_program_points.append(point)

        for d in ir.defs(ins):
            point = (i, "after", d)
            make_set(parent, point)

            if point not in visited_points:
                visited_points.add(point)
                all_program_points.append(point)

    for i, ins in enumerate(instruction):
        defineds = ir.defs(ins)
        alive_in_the_instruction = points.before[i] & points.after[i]

        for v in alive_in_the_instruction:
            if v not in defineds:
                union(parent, (i, "before", v), (i, "after", v))

    for block in cfg.blocks.values():
        for i in range(block.start, block.stop -1):
            alive_between_instructions = points.after[i] & points.before[i +1]
            for v in alive_between_instructions:
                union(parent, (i, "after", v), (i+1, "before", v))

    for block in cfg.blocks.values():
        if block.start >= block.stop:
            continue

        last_index = block.stop - 1

        for successor_id in block.successors:
            successor_block = cfg.blocks[successor_id]
            if successor_block.start >= successor_block.stop:
                continue

            first_index = successor_block.start
            alive_in_edge = points.after[last_index] & points.before[first_index]

            for v in alive_in_edge:
                union(parent, (last_index, "after", v), (first_index, "before", v))


    live_range_by_root = {}
    states_to_lr = {}
    next_id_lr = 0 

    for point in all_program_points:
        root = find(parent, point)
        if root not in live_range_by_root:
            live_range_by_root[root] = ir.VReg(owner=cfg.function.function, id = next_id_lr)
            next_id_lr = next_id_lr +1
        states_to_lr[point] = live_range_by_root[root]

    return states_to_lr



def make_set(parent, program_point):

    if program_point not in parent:
        parent[program_point] = program_point


def find(parent, program_point ):

    current_point = program_point

    while parent[current_point] != current_point:
        parent[current_point] = parent[parent[current_point]]
        current_point = parent[current_point]

    return current_point

def union(parent, program_point_a, program_point_b):
    raiz_a = find(parent, program_point_a)
    raiz_b = find(parent, program_point_b)

    if raiz_a != raiz_b:
        parent[raiz_b] = raiz_a




