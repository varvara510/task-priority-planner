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

   
def priority(task, today):
    """Приоритет по формуле P = W * U: W - важность, U - срочность."""
    days_left = (datetime.fromisoformat(task["deadline"]).date() - today).days
    if days_left < 0:
        urgency = 3
    elif days_left <= 3:
        urgency = 2
    else:
        urgency = 1
    return task["importance"] * urgency, days_left

def show_tasks(tasks):
    if not tasks:
        print("Список задач пуст.")
        return
    today = date.today()
    ranked = sorted(tasks, key=lambda t: priority(t, today)[0], reverse=True)
    print("\n№  Приоритет   Срок      Осталось   Задача")
    for i, task in enumerate(ranked, 1):
        p, days_left = priority(task, today)
        deadline = datetime.fromisoformat(task["deadline"]).strftime("%d.%m.%Y")
        if days_left < 0:
            status, mark = "ПРОСРОЧЕНА", "!!!"
        elif days_left == 0:
            status, mark = "сегодня", "   "
        else:
            status, mark = f"{days_left} дн.", "   "
        print(f"{i:>2}. {p:^9} {deadline:>10} {status:>9} {mark} {task['title']}")

def delete_task(tasks):
    if not tasks:
        print("Список задач пуст.")
        return
    show_tasks(tasks)
    title = input("Введите название задачи для удаления: ").strip()
    for task in tasks:
        if task["title"] == title:
            tasks.remove(task)
            save_tasks(tasks)
            print("Задача удалена.")
            return
    print("Задача с таким названием не найдена.")

def main():
    tasks = load_tasks()
    while True:
        print("\n=== Планировщик приоритизации задач ===")
        print("1 - Добавить задачу")
        print("2 - Показать список задач (по приоритету)")
        print("3 - Удалить задачу")
        print("4 - Выход")
        choice = input("Выберите пункт меню: ").strip()
        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            show_tasks(tasks)
        elif choice == "3":
            delete_task(tasks)
        elif choice == "4":
            print("Работа завершена.")
            break
        else:
            print("Ошибка: введите число от 1 до 4.")


if __name__ == "__main__":
    main()
