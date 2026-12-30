
from data.puzzles import PUZZLES

from algorithms.backtracking_solver import solve_backtracking
from algorithms.mrv_solver import solve_mrv
from algorithms.logic_solver import solve_logic
from algorithms.advanced_logic_solver import solve_advanced_logic


def run_benchmarks():

    algorithms = {
        "Backtracking": solve_backtracking,
        "MRV": solve_mrv,
        "Logic Solver": solve_logic,
        "Advanced Logic": solve_advanced_logic
    }

    results = []

    for difficulty, puzzle in PUZZLES.items():

        print("\n" + "=" * 65)
        print("DIFFICULTY:", difficulty.upper())
        print("=" * 65)

        for algorithm_name, algorithm in algorithms.items():

            result = algorithm(puzzle)

            steps = result.get(
                "logical_steps",
                result.get("steps", [])
            )

            nodes = result.get("nodes_explored", 0)

            results.append({
                "difficulty": difficulty,
                "algorithm": algorithm_name,
                "solved": result["solved"],
                "execution_time": result["execution_time"],
                "nodes_explored": nodes,
                "logical_steps": len(steps)
            })

            print("\nAlgorithm:", algorithm_name)
            print("Solved:", result["solved"])
            print("Execution time:", round(result["execution_time"], 6), "seconds")
            print("Nodes explored:", nodes)
            print("Logical steps:", len(steps))

    return results
