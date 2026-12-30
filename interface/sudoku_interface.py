
import gradio as gr

from data.puzzles import PUZZLES
from algorithms.sudoku_engine import validate_board
from algorithms.hint_solver import get_hint

from algorithms.backtracking_solver import solve_backtracking
from algorithms.mrv_solver import solve_mrv
from algorithms.logic_solver import solve_logic
from algorithms.advanced_logic_solver import solve_advanced_logic
from algorithms.pointing_pair_solver import solve_pointing_pairs
from algorithms.x_wing_solver import solve_x_wing
from algorithms.naked_triples_solver import solve_naked_triples
from algorithms.csp_heuristics_solver import solve_csp_heuristics


SOLVERS = {
    "Backtracking": solve_backtracking,
    "MRV": solve_mrv,
    "Logic Solver": solve_logic,
    "Advanced Logic": solve_advanced_logic,
    "Pointing Pairs": solve_pointing_pairs,
    "X-Wing": solve_x_wing,
    "Naked Triples": solve_naked_triples,
    "MRV + Degree + LCV": solve_csp_heuristics
}


def load_puzzle(difficulty):
    return [row[:] for row in PUZZLES[difficulty]]


def clear_puzzle():
    empty_grid = [[0 for _ in range(9)] for _ in range(9)]
    return empty_grid, empty_grid, "", ""


def parse_grid(grid):

    try:
        if grid is None or len(grid) != 9:
            raise ValueError("The board must contain exactly 9 rows.")

        board = []

        for row in grid:

            if len(row) != 9:
                raise ValueError("Every row must contain exactly 9 cells.")

            new_row = []

            for value in row:

                if value is None or str(value).strip() == "":
                    value = 0

                if isinstance(value, float) and not value.is_integer():
                    raise ValueError("Only whole numbers are allowed.")

                number = int(value)

                if number < 0 or number > 9:
                    raise ValueError("Only numbers from 0 to 9 are allowed.")

                new_row.append(number)

            board.append(new_row)

        if not validate_board(board):
            raise ValueError("Invalid Sudoku: repeated numbers detected.")

        return board, None

    except (ValueError, TypeError) as error:
        return None, str(error)


def solve_puzzle(grid, algorithm):

    puzzle, error = parse_grid(grid)

    if error:
        return [[0 for _ in range(9)] for _ in range(9)], (
            "Input Error: " + error
        )

    result = SOLVERS[algorithm](puzzle)

    if not result["solved"]:
        return [[0 for _ in range(9)] for _ in range(9)], (
            "This algorithm could not solve the selected puzzle."
        )

    solution = result["solution"]

    nodes = result.get("nodes_explored", "Not applicable")

    status = (
        "Solved successfully!\n"
        f"Algorithm: {algorithm}\n"
        f"Execution time: {result['execution_time']:.6f} seconds\n"
        f"Nodes explored: {nodes}"
    )

    return solution, status


def show_hint(grid):

    puzzle, error = parse_grid(grid)

    if error:
        return "Input Error: " + error

    result = get_hint(puzzle)

    if not result["success"]:
        return result["message"]

    hint = result["hint"]

    return (
        "Hint found successfully!\n"
        f"Row: {hint['row']}\n"
        f"Column: {hint['column']}\n"
        f"Suggested number: {hint['number']}"
    )


def create_interface():

    with gr.Blocks(title="Sudoku AI") as demo:

        gr.Markdown(
            """
            # Sudoku AI
            ### Intelligent Sudoku Puzzle Solver

            Enter a puzzle, select an AI algorithm, solve it, or request a hint.
            """
        )

        gr.Markdown("---")
        gr.Markdown("## 1. Sudoku Puzzle")

        difficulty = gr.Dropdown(
            choices=list(PUZZLES.keys()),
            value="Easy",
            label="Load Sample Puzzle"
        )

        puzzle_input = gr.Dataframe(
            value=load_puzzle("Easy"),
            headers=["1", "2", "3", "4", "5", "6", "7", "8", "9"],
            datatype="number",
            row_count=(9, "fixed"),
            column_count=(9, "fixed"),
            type="array",
            interactive=True,
            label="Editable 9 × 9 Sudoku Board"
        )

        difficulty.change(
            fn=load_puzzle,
            inputs=difficulty,
            outputs=puzzle_input
        )

        gr.Markdown(
            "Enter numbers from 1 to 9. Use 0 or an empty cell for blanks."
        )

        gr.Markdown("---")
        gr.Markdown("## 2. Select AI Algorithm")

        algorithm = gr.Dropdown(
            choices=list(SOLVERS.keys()),
            value="MRV",
            label="Choose Algorithm"
        )

        with gr.Row():

            run_button = gr.Button(
                "Run Solver",
                variant="primary"
            )

            hint_button = gr.Button("Get Hint")

            clear_button = gr.Button("Clear Board")

        gr.Markdown("---")
        gr.Markdown("## 3. Solved Sudoku")

        solution_output = gr.Dataframe(
            headers=["1", "2", "3", "4", "5", "6", "7", "8", "9"],
            datatype="number",
            row_count=(9, "fixed"),
            column_count=(9, "fixed"),
            type="array",
            interactive=False,
            label="Solution"
        )

        status_output = gr.Textbox(
            label="Performance Results",
            lines=4
        )

        hint_output = gr.Textbox(
            label="Sudoku Hint",
            lines=4
        )

        run_button.click(
            fn=solve_puzzle,
            inputs=[puzzle_input, algorithm],
            outputs=[solution_output, status_output]
        )

        hint_button.click(
            fn=show_hint,
            inputs=puzzle_input,
            outputs=hint_output
        )

        clear_button.click(
            fn=clear_puzzle,
            outputs=[
                puzzle_input,
                solution_output,
                status_output,
                hint_output
            ]
        )

        gr.Markdown(
            """
            ---
            **Sudoku AI** | Intelligent Puzzle Solving System
            """
        )

    return demo
