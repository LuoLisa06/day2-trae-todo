import argparse
import json
import os

TODO_FILE = "todos.json"


def load_todos():
    if os.path.exists(TODO_FILE):
        with open(TODO_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def save_todos(todos):
    with open(TODO_FILE, "w", encoding="utf-8") as f:
        json.dump(todos, f, ensure_ascii=False, indent=2)


def add_todo(text):
    todos = load_todos()
    todo_id = max(t["id"] for t in todos) + 1 if todos else 1
    todos.append({"id": todo_id, "text": text, "done": False})
    save_todos(todos)
    print(f"[OK] 添加任务: {text}")


def list_todos():
    todos = load_todos()
    if not todos:
        print("暂无任务")
        return
    
    print("\n待办任务列表:")
    print("-" * 40)
    for i, todo in enumerate(todos, 1):
        status = "x" if todo["done"] else " "
        print(f"{i}. [{status}] {todo['text']}")
    print("-" * 40)


def delete_todo(index):
    todos = load_todos()
    if not todos:
        print("暂无任务")
        return
    
    if index < 1 or index > len(todos):
        print(f"错误: 无效的索引 {index}")
        return
    
    removed = todos.pop(index - 1)
    save_todos(todos)
    print(f"[DEL] 删除任务: {removed['text']}")


def main():
    parser = argparse.ArgumentParser(description="简单的命令行 Todo 工具")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="添加新任务")
    add_parser.add_argument("text", nargs="+", help="任务内容")

    subparsers.add_parser("list", help="列出所有任务")

    delete_parser = subparsers.add_parser("delete", help="删除任务")
    delete_parser.add_argument("index", type=int, help="任务索引")

    args = parser.parse_args()

    if args.command == "add":
        add_todo(" ".join(args.text))
    elif args.command == "list":
        list_todos()
    elif args.command == "delete":
        delete_todo(args.index)


if __name__ == "__main__":
    main()