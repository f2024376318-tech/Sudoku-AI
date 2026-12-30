
import gradio as gr
from interface.sudoku_interface import create_interface


def main():
    demo = create_interface()

    demo.launch(
        share=True,
        debug=True,
        theme=gr.themes.Soft(
            primary_hue="blue",
            secondary_hue="slate",
            neutral_hue="slate"
        )
    )


if __name__ == "__main__":
    main()
