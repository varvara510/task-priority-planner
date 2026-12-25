import json
import os
from datetime import datetime, date

DATA_FILE = "tasks.json"


def load_tasks():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    return []


def save_tasks(tasks):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(tasks, file, ensure_ascii=False, indent=2)


def add_task(tasks):
    title = input("Название задачи: ").strip()
    if not title:
        print("Ошибка: название не может быть пустым.")
        return
    while True:
        raw = input("Срок выполнения (ДД.ММ.ГГГГ): ").strip()
        try:
            deadline = datetime.strptime(raw, "%d.%m.%Y").date()
            break
        except ValueError:
            print("Ошибка: дата в формате ДД.ММ.ГГГГ, например 20.12.2026.")

while True:
        raw = input("Важность (1 - низкая, 2 - средняя, 3 - высокая): ").strip()
        if raw in ("1", "2", "3"):
            importance = int(raw)
            break
        print("Ошибка: введите 1, 2 или 3.")
    tasks.append({
        "title": title,
        "deadline": deadline.isoformat(),
        "importance": importance
    })
    save_tasks(tasks)
    print("Задача добавлена.")
   