class Teacher:
    def __init__(self, first_name: str, last_name: str, age: int, email: str, can_teach_subjects: set[str]):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.email = email
        self.can_teach_subjects = set(can_teach_subjects)
        self.assigned_subjects = set()

    def __repr__(self):
        return f"{self.first_name} {self.last_name} {self.age}"
    

def create_schedule(subjects, teachers):
        uncovered_subjects = set(subjects)
        schedule = []

        while uncovered_subjects:
            best_teacher = None
            best_covered = set()

            for teacher in teachers:
                can_cover = teacher.can_teach_subjects & uncovered_subjects
                if len(can_cover) > len(best_covered):
                    best_teacher = teacher
                    best_covered = can_cover
                elif len(can_cover) == len(best_covered) and best_teacher:
                    if teacher.age <best_teacher.age:
                        best_teacher = teacher
                        best_covered = can_cover

            if not best_teacher or not best_covered:
                return None
            
            best_teacher.assigned_subjects = best_covered
            schedule.append(best_teacher)

            uncovered_subjects -= best_covered

            teachers.remove(best_teacher)

        return schedule
    
if __name__ == '__main__':
    subjects = {'Математика', 'Фізика', 'Хімія', 'Інформатика', 'Біологія'}

    teachers = [
        Teacher('Олександр', 'Іваненко', 45, 'o.ivanenko@example.com', {'Математика', 'Фізика'}),
        Teacher('Марія', 'Петренко', 38, 'm.petrenko@example.com', {'Хімія'}),
        Teacher('Сергій', 'Коваленко', 50, 's.kovalenko@example.com', {'Інформатика', 'Математика'}),
        Teacher('Наталія', 'Шевченко', 29, 'n.shevchenko@example.com', {'Біологія', 'Хімія'}),
        Teacher('Дмитро', 'Бондаренко', 35, 'd.bondarenko@example.com', {'Фізика', 'Інформатика'}),
        Teacher('Олена', 'Гриценко', 42, 'o.grytsenko@example.com', {'Біологія'})
    ]

    schedule = create_schedule(subjects, teachers)

    if schedule:
        print("Розклад занять:\n")
        for teacher in schedule:
            print(f"{teacher.first_name} {teacher.last_name}, {teacher.age} років, email: {teacher.email}")
            print(f"   Викладає предмети: {', '.join(teacher.assigned_subjects)}\n")
    else:
        print("Неможливо покрити всі предмети наявними викладачами.")
