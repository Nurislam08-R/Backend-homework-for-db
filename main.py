from db import engine, SessionLocal, Base
from models import User, Task, Tag, Profile

Base.metadata.create_all(bind=engine)

def main():
    db = SessionLocal()

    try:
        print("=== Демонстрация CRUD операций ===\n")

        print("1. Создание пользователей (CREATE)")
        user1 = User(username="alice", email="alice@example.com")
        user2 = User(username="bob", email="bob@example.com")
        db.add(user1)
        db.add(user2)
        db.commit()
        db.refresh(user1)
        db.refresh(user2)
        print(f"Создан пользователь: {user1}")
        print(f"Создан пользователь: {user2}\n")

        print("2. Создание профилей (One-to-One)")
        profile1 = Profile(bio="Люблю программировать", user_id=user1.id)
        profile2 = Profile(bio="Интересуюсь дизайном", user_id=user2.id)
        db.add(profile1)
        db.add(profile2)
        db.commit()
        print(f"Создан профиль: {profile1.bio} для {profile1.user.username}")
        print(f"Создан профиль: {profile2.bio} для {profile2.user.username}\n")

        print("3. Создание тегов (CREATE)")
        tag1 = Tag(name="urgent")
        tag2 = Tag(name="work")
        tag3 = Tag(name="personal")
        db.add_all([tag1, tag2, tag3])
        db.commit()
        print(f"Создан тег: {tag1}")
        print(f"Создан тег: {tag2}")
        print(f"Создан тег: {tag3}\n")

        print("4. Создание задач (CREATE)")
        task1 = Task(title="Купить продукты", description="Молоко, хлеб, яйца", status="pending", user_id=user1.id)
        task2 = Task(title="Закончить отчет", description="Ежемесячный отчет по продажам", status="in_progress", user_id=user2.id)
        task3 = Task(title="Позвонить маме", description="Поздравить с днем рождения", status="pending", user_id=user1.id)
        db.add_all([task1, task2, task3])
        db.commit()
        db.refresh(task1)
        db.refresh(task2)
        db.refresh(task3)
        print(f"Создана задача: {task1}")
        print(f"Создана задача: {task2}")
        print(f"Создана задача: {task3}\n")

        print("5. Связывание задач с тегами")
        task1.tags.append(tag1)
        task1.tags.append(tag3)
        task2.tags.append(tag2)
        task3.tags.append(tag3)
        db.commit()
        print("Задачи связаны с тегами\n")

        print("6. Чтение данных (READ)")
        users = db.query(User).all()
        print("Все пользователи:")
        for user in users:
            print(f"  {user}")
            if user.profile:
                print(f"    Профиль: {user.profile.bio}")
            print(f"    Задачи пользователя:")
            for task in user.tasks:
                print(f"      {task} (теги: {[tag.name for tag in task.tags]})")
        print()

        tasks = db.query(Task).all()
        print("Все задачи:")
        for task in tasks:
            print(f"  {task} (пользователь: {task.user.username}, теги: {[tag.name for tag in task.tags]})")
        print()

        tags = db.query(Tag).all()
        print("Все теги:")
        for tag in tags:
            print(f"  {tag} (задачи: {[task.title for task in tag.tasks]})")
        print()

        print("7. Обновление данных (UPDATE)")
        task_to_update = db.query(Task).filter(Task.title == "Купить продукты").first()
        if task_to_update:
            task_to_update.status = "completed"
            db.commit()
            print(f"Обновлена задача: {task_to_update}")
        print()

        print("8. Удаление данных (DELETE)")
        task_to_delete = db.query(Task).filter(Task.title == "Позвонить маме").first()
        if task_to_delete:
            db.delete(task_to_delete)
            db.commit()
            print(f"Удалена задача: {task_to_delete}")
        print()

        print("9. Финальное состояние базы данных")
        users = db.query(User).all()
        for user in users:
            print(f"Пользователь: {user}")
            if user.profile:
                print(f"  Профиль: {user.profile.bio}")
            for task in user.tasks:
                print(f"  Задача: {task} (теги: {[tag.name for tag in task.tags]})")
        print()

    finally:
        db.close()

if __name__ == "__main__":
    main()




