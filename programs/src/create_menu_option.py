import tkinter as tk
from collections.abc import Callable

def create_menu_option(
    canvas: tk.Canvas,
    height: int,
    text: str,
    *operations: Callable
):
    text_id = canvas.create_text(
        180,
        height,
        text=text,
        font=("Arial", 11, "bold"),
        fill="white",
        tags=("menu_option",)
    )

    canvas.tag_bind(
        text_id,
        "<Button-1>",
        lambda event: [operation() for operation in operations]
    )

    canvas.tag_bind(
        text_id,
        "<Enter>",
        lambda event: canvas.itemconfig(
            text_id,
            fill="#90E0EF"
        )
    )

    canvas.tag_bind(
        text_id,
        "<Leave>",
        lambda event: canvas.itemconfig(
            text_id,
            fill="white"
        )
    )


def delete_menu_option(canvas: tk.Canvas, text: str) -> None:
    for item_id in canvas.find_withtag("menu_option"):
        if canvas.itemcget(item_id, "text") == text:
            canvas.delete(item_id)