"""シンプルな Todo アプリ (コマンドライン版) のメイン画面。

実行: python3 practice.py

ファイル構成:
  practice.py … メニューとアプリの流れ (このファイル)
  todo.py     … タスクの追加・切り替え・削除
  display.py  … 一覧の表示と番号の入力
  storage.py  … todos.json への保存・読み込み
"""

from display import ask_number, show_todos
from storage import load_todos, save_todos
from todo import add_todo, delete_todo, toggle_todo

MENU = """
===== Todo アプリ =====
1. 一覧を表示
2. タスクを追加
3. 完了/未完了を切り替え
4. タスクを削除
5. 終了
"""


def handle_add(todos: list[dict]) -> bool:
    title = input("タスク名: ").strip()
    if not title:
        print("タスク名が空です。")
        return False
    add_todo(todos, title)
    print(f"「{title}」を追加しました。")
    return True


def handle_toggle(todos: list[dict]) -> bool:
    index = ask_number(todos, "切り替える番号: ")
    if index is None:
        return False
    todo = toggle_todo(todos, index)
    state = "完了" if todo["done"] else "未完了"
    print(f"「{todo['title']}」を{state}にしました。")
    return True


def handle_delete(todos: list[dict]) -> bool:
    index = ask_number(todos, "削除する番号: ")
    if index is None:
        return False
    removed = delete_todo(todos, index)
    print(f"「{removed['title']}」を削除しました。")
    return True


# 変更があれば True を返す操作。True のときだけ保存する。
ACTIONS = {"2": handle_add, "3": handle_toggle, "4": handle_delete}


def main() -> None:
    todos = load_todos()
    while True:
        print(MENU)
        choice = input("番号を選んでください: ").strip()

        if choice == "1":
            show_todos(todos)
        elif choice in ACTIONS:
            if ACTIONS[choice](todos):
                save_todos(todos)
        elif choice == "5":
            print("終了します。")
            break
        else:
            print("1〜5 の番号を入力してください。")


if __name__ == "__main__":
    main()
