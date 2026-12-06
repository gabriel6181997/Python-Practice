"""保存・読み込み機能: タスクを todos.json に保存する。"""

from __future__ import annotations

import json
from pathlib import Path

DATA_FILE = Path(__file__).parent / "todos.json"


BACKUP_FILE = DATA_FILE.with_name(DATA_FILE.name + ".bak")


def load_todos() -> list[dict]:
    """タスクを読み込む。読めないときは空のリストで始める。"""
    if not DATA_FILE.exists():
        return []
    try:
        return json.loads(DATA_FILE.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        # 壊れたファイルを次の保存で上書きしないよう、退避しておく。
        DATA_FILE.replace(BACKUP_FILE)
        print(f"{DATA_FILE.name} が壊れていたため {BACKUP_FILE.name} に退避しました。")
        print("空のリストで始めます。")
        return []
    except OSError as e:
        print(f"{DATA_FILE.name} を読み込めませんでした: {e}")
        print("空のリストで始めます。")
        return []


def save_todos(todos: list[dict]) -> bool:
    """タスクを保存する。成功したら True、失敗したら False を返す。"""
    try:
        DATA_FILE.write_text(
            json.dumps(todos, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        return True
    except OSError as e:
        print(f"保存に失敗しました: {e}")
        return False
