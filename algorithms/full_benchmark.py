
import time
import statistics
import pandas as pd

from data.puzzles import PUZZLES
from data.advanced_puzzles import ADVANCED_PUZZLES

from algorithms.backtracking_solver import solve_backtracking
from algorithms.mrv_solver import solve_mrv
from algorithms.logic_solver import solve_logic
from algorithms.advanced_logic_solver import solve_advanced_logic
from algorithms.pointing_pair_solver import solve_pointing_pairs
from algorithms.x_wing_solver import solve_x_wing
from algorithms.naked_triples_solver import solve_naked_triples
from algorithms.csp_heuristics_solver import solve_csp_heuristics


def run_full_benchmark(repeats=5):

    algorithms = {
        "Backtracking": solve_backtracking,
        "MRV": solve_mrv,
        "Logic Solver": solve_logic,
        "Advanced Logic": solve_advanced_logic,
        "Pointing Pairs": solve_pointing_pairs,
        "X-Wing": solve_x_wing,
        "Naked Triples": solve_naked_triples,
        "MRV + Degree + LCV": solve_csp_heuristics
    }

    puzzles = {
        **PUZZLES,
        "Expert": ADVANCED_PUZZLES["Expert"]
    }

    results = []

    for difficulty, puzzle in puzzles.items():

        print("\n" + "=" * 65)
        print("PUZZLE:", difficulty.upper())
        print("=" * 65)

        for name, algorithm in algorithms.items():

            times = []
            solved_results = []
            nodes = []
            logical_steps = []

            # Warm-up run
            algorithm(puzzle)

            # Repeated measurements
            for _ in range(repeats):

                result = algorithm(puzzle)

                times.append(result["execution_time"])
                solved_results.append(result["solved"])

                if "nodes_explored" in result:
                    nodes.append(result["nodes_explored"])

                steps = result.get("logical_steps", result.get("steps", []))
                logical_steps.append(len(steps))

            average_nodes = (
                round(statistics.mean(nodes), 2)
                if nodes else None
            )

            results.append({
                "Difficulty": difficulty,
                "Algorithm": name,
                "Solved": all(solved_results),
                "Average Time": statistics.mean(times),
                "Median Time": statistics.median(times),
                "Average Nodes": average_nodes,
                "Average Logical Steps": round(
                    statistics.mean(logical_steps), 2
                )
            })

            print(
                name,
                "| Solved:", all(solved_results),
                "| Average time:", round(statistics.mean(times), 6),
                "| Nodes:", average_nodes
            )

    return pd.DataFrame(results)
