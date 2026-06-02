from dataclasses import dataclass, field


@dataclass
class Teacher:
    first_name: str
    last_name: str
    age: int
    email: str
    can_teach_subjects: set[str]
    assigned_subjects: set[str] = field(default_factory=set)


def create_schedule(
    subjects: set[str], teachers: list[Teacher]
) -> list[Teacher] | None:
    uncovered_subjects = set(subjects)

    for teacher in teachers:
        teacher.assigned_subjects.clear()

    selected_teachers: list[Teacher] = []

    while uncovered_subjects:
        best_teacher = None
        best_subjects: set[str] = set()

        for teacher in teachers:
            available_subjects = teacher.can_teach_subjects & uncovered_subjects

            if not available_subjects:
                continue

            if (
                best_teacher is None
                or len(available_subjects) > len(best_subjects)
                or (
                    len(available_subjects) == len(best_subjects)
                    and teacher.age < best_teacher.age
                )
            ):
                best_teacher = teacher
                best_subjects = available_subjects

        if best_teacher is None:
            return None

        best_teacher.assigned_subjects.update(best_subjects)
        uncovered_subjects -= best_subjects

        if best_teacher not in selected_teachers:
            selected_teachers.append(best_teacher)

    return selected_teachers


if __name__ == "__main__":
    subjects = {"Математика", "Фізика", "Хімія", "Інформатика", "Біологія"}

    teachers = [
        Teacher(
            "Олександр", "Іваненко", 45, "o.ivanenko@example.com",
            {"Математика", "Фізика"},
        ),
        Teacher(
            "Марія", "Петренко", 38, "m.petrenko@example.com",
            {"Хімія"},
        ),
        Teacher(
            "Сергій", "Коваленко", 50, "s.kovalenko@example.com",
            {"Інформатика", "Математика"},
        ),
        Teacher(
            "Наталія", "Шевченко", 29, "n.shevchenko@example.com",
            {"Біологія", "Хімія"},
        ),
        Teacher(
            "Дмитро", "Бондаренко", 35, "d.bondarenko@example.com",
            {"Фізика", "Інформатика"},
        ),
        Teacher(
            "Олена", "Гриценко", 42, "o.grytsenko@example.com",
            {"Біологія"},
        ),
    ]

    schedule = create_schedule(subjects, teachers)

    if schedule:
        print("Розклад занять:")
        for teacher in schedule:
            print(
                f"{teacher.first_name} {teacher.last_name}, {teacher.age} років, email: {teacher.email}"
            )
            print(
                f"\tВикладає предмети: {', '.join(sorted(teacher.assigned_subjects))}\n"
            )
    else:
        print("Неможливо покрити всі предмети наявними викладачами.")
