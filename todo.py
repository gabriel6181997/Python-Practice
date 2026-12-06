"""タスク操作機能: 追加・完了切り替え・削除。"""

from __future__ import annotations


def add_todo(todos: list[dict], title: str) -> None:
    todos.append({"title": title, "done": False})


def toggle_todo(todos: list[dict], index: int) -> dict:
    todos[index]["done"] = not todos[index]["done"]
    return todos[index]


def delete_todo(todos: list[dict], index: int) -> dict:
    return todos.pop(index)
