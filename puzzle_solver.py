#################################################################
# FILE : ex8.py
# WRITER : Sophia_Rukhadze , sophiarukhadze , 345644744
# EXERCISE : intro2cs ex8 2025
# DESCRIPTION: in this exercise we are solving a grid puzzle
# with the help of numerous functions using visibility rules
# and constraints
#################################################################

from typing import List, Tuple, Set, Optional


# We define the types of a partial picture and a constraint (for type checking).
Picture = List[List[int]]
Constraint = Tuple[int, int, int]

# a helper function that counts how many cells are visible in a row or
# a column from the starting position
def visible_in_line(line: List[int], position: int, assume_unknown: int):
    effective_line = [
        assume_unknown if cell == -1  else cell
        for cell in line
    ]

    if effective_line[position] == 0:
        return 0

    count_visible = 1  #we see ourselves if the cell is white

    #looking right and downward
    index = position + 1
    while index < len(effective_line) and effective_line[index] == 1:
        count_visible += 1
        index += 1

    #looking left and upward
    index = position - 1
    while index >= 0 and effective_line[index] == 1:
        count_visible += 1
        index -= 1

    return count_visible

# a helper function that counts how many cells are visible from cell at
# different indexes
def visible_from_cell(picture: Picture, row_index: int, column_index: int, assume_unknown: int):
    cell_value = picture[row_index][column_index]
    effective_value = assume_unknown if cell_value == -1 else cell_value

    if effective_value == 0: # a black cell can't see anything
        return 0

    # counting visibility in a row
    row_visibility = visible_in_line(picture[row_index], column_index, assume_unknown)

    column_values = [picture[r][column_index] for r in range(len(picture))]
    column_visibility = visible_in_line(column_values, row_index, assume_unknown)

    #subtracting 1 because the cell itself is counted twice
    return row_visibility + column_visibility - 1


# a function where unknown cells are treated as white
def max_seen_cells(picture: Picture, row: int, col: int) -> int:
    return visible_from_cell(picture, row, col, assume_unknown=1)

# a function where unknown cells are treated as black
def min_seen_cells(picture: Picture, row: int, col: int) -> int:
    return visible_from_cell(picture, row, col, assume_unknown=0)

# checking all the constraints
# 0 - at least one constraint is impossible
# 1 - all constraints are satisfied
# 2 - no violations, but at least one constraint is undecided
def check_constraints(picture: Picture, constraints_set: Set[Constraint]) -> int:
    all_constraints_satisfied = True

    for row_index, column_index, target_visibility in constraints_set:

        # minimum number of visible cells
        minimum = min_seen_cells(picture, row_index, column_index)

        #maximum number of visible cells
        maximum = max_seen_cells(picture, row_index, column_index)

        #out of range - impossible
        if target_visibility < minimum or target_visibility > maximum:
            return 0

        if not(minimum == maximum == target_visibility):
            all_constraints_satisfied = False

    return 1 if all_constraints_satisfied else 2

# a function that helps build an n x m picture with all the constraints
# satisfied and returns a completed picture(or no solution if it doesn't exist)
def solve_puzzle(constraints_set: Set[Constraint], n: int, m: int) -> Optional[Picture]:
    picture : Picture = [[-1 for _ in range(m)] for _ in range(n)]

    #choosing the next cell
    def next_cell():
        for row_index in range(n):
            for column_index in range(m):
                if picture[row_index][column_index] == -1:
                    return (row_index, column_index)

        return None # if there are no unknown cells left

    def backtrack():
        constraints_status = check_constraints(picture, constraints_set)

        # if it is impossible
        if constraints_status == 0:
            return None

        # if everything is decided
        cell = next_cell()
        if cell is None:
            if constraints_status == 1:
                return [row[:] for row in picture]
            else:
                return None

        row_index, column_index = cell

        # trying both options
        for choice in (0, 1):
            picture[row_index][column_index] = choice
            result = backtrack()

            if result is not None:
                return result

        #backtracking
        picture[row_index][column_index] = -1
        return None

    return backtrack()


# this function counts how many solutions exist
def how_many_solutions(constraints_set: Set[Constraint], n: int, m: int) -> int:
    picture : Picture = [[-1 for _ in range(m)] for _ in range(n)]
    solutions_count = 0

    #choosing the next unknown cell
    def next_cell():
        for row_index in range(n):
            for column_index in range(m):
                if picture[row_index][column_index] == -1:
                    return (row_index, column_index)

        return None

    def backtrack():
        nonlocal solutions_count
        constraints_status = check_constraints(picture, constraints_set)

        #impossible
        if constraints_status == 0:
            return

        cell = next_cell()

        # no unknowns left
        if cell is None:
            if constraints_status == 1:
                solutions_count += 1
            return

        row_index, column_index = cell

        for choice in (0, 1):
            picture[row_index][column_index] = choice
            backtrack()

        picture[row_index][column_index] = -1

    backtrack()
    return solutions_count


# a function that generates the puzzle
def generate_puzzle(picture: Picture) -> Set[Constraint]:
    #unpacking the puzzle
    n, m = len(picture), len(picture[0])

    # building the full constraint set
    full_constraints: Set[Constraint] = set()

    for row_index in range(n):
        for column_index in range(m):
            exact_visibility = visible_from_cell(picture, row_index, column_index, assume_unknown=0)
            full_constraints.add((row_index, column_index, exact_visibility))


    #removing the constraints
    kept_constraints: Set[Constraint] = set(full_constraints)
    changed = True

    while changed:
        changed = False
        #iterating
        for constraint in list(kept_constraints):
             kept_constraints.remove(constraint)
             if how_many_solutions(kept_constraints, n, m) == 1:
                changed = True

             else:
                kept_constraints.add(constraint)

    return kept_constraints


















