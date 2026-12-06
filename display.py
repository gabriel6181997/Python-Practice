"""表示・入力機能: 一覧の表示と番号の入力。"""

from __future__ import annotations


def show_todos(todos: list[dict]) -> None:
    if not todos:
        print("タスクはありません。")
        return
    for i, todo in enumerate(todos, start=1):
        mark = "✔" if todo["done"] else " "
        print(f"{i}. [{mark}] {todo['title']}")


def ask_number(todos: list[dict], prompt: str) -> int | None:
    """番号を入力してもらい、0始まりのインデックスを返す。不正なら None。"""
    show_todos(todos)
    if not todos:
        return None
    text = input(prompt).strip()
    if text.isdigit() and 1 <= int(text) <= len(todos):
        return int(text) - 1
    print("正しい番号を入力してください。")
    return None
