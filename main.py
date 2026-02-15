import os

FILE_NAME = "tasks.txt"

# تحميل المهام من الملف
def load_tasks():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r", encoding="utf-8") as file:
        return [line.strip() for line in file.readlines()]

# حفظ المهام في الملف
def save_tasks(tasks):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        for task in tasks:
            file.write(task + "\n")

# عرض المهام
def show_tasks(tasks):
    if not tasks:
        print("لا يوجد مهام حالياً ✅")
    else:
        print("\nقائمة المهام:")
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")

# البرنامج الرئيسي
def main():
    tasks = load_tasks()

    while True:
        print("\n--- To-Do List ---")
        print("1. إضافة مهمة")
        print("2. عرض المهام")
        print("3. حذف مهمة")
        print("4. خروج")

        choice = input("اختاري رقم: ")

        if choice == "1":
            task = input("اكتبي المهمة: ")
            tasks.append(task)
            save_tasks(tasks)
            print("تمت إضافة المهمة ✅")

        elif choice == "2":
            show_tasks(tasks)

        elif choice == "3":
            show_tasks(tasks)
            try:
                task_number = int(input("رقم المهمة للحذف: "))
                if 1 <= task_number <= len(tasks):
                    removed = tasks.pop(task_number - 1)
                    save_tasks(tasks)
                    print(f"تم حذف: {removed} ❌")
                else:
                    print("رقم غير صحيح!")
            except ValueError:
                print("من فضلك اكتبي رقم صحيح!")

        elif choice == "4":
            print("مع السلامة 👋")
            break

        else:
            print("اختيار غير صحيح!")

if __name__ == "__main__":
    main()
