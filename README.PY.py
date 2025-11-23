##PYTON HOME WORK 1

class Mentor:
    def __init__(self,name,surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

class lecture(Mentor):
    pass

class Reviewer(Mentor):
    pass

lecturer = lecture("Иван", "Иванов")
reviewer = Reviewer("Петр", "Петров")

print(isinstance(lecturer, Mentor))
print(isinstance(reviewer, Mentor))
print(lecturer.courses_attached)
print(reviewer.courses_attached)


## HOME WORK 2

class Mentor:
    def __init__(self,name,surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

class Reviewer(Mentor):
    def rate_hw(self, student, course, grade):
        if (isinstance(student, Student) and
            course in self.courses_attached and
            course in student.courses_in_progress):

            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'

class Student:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecturer(self, lecturer, course, grade):

        if (isinstance(lecturer, Lecturer) and
            course in lecturer.courses_attached and
            course in self.courses_in_progress and 1 <= grade <= 10):

            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else:
                return 'Ошибка'



## HOME WORK 3

class Mentor:
    def __init__(self,name,surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

    def __str__(self):
        return f"имя: {self.name}\nфамилия: {self.surname}"

class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def average_grade(self):
        if not self.grades:
            return 0
        all_grades = []
        for grades_list in self.grades.values():
            all_grades.extend(grades_list)

        return sum(all_grades) / len(all_grades)

    def __str__(self):
        base_info = super().__str__()
        return f"{base_info}\nСредняя оценка за лекции: {self.average_grade():.1f}"

    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            print('Not a lecturer')
            return
        return self.average_grade() < other.average_grade()

    def __le__(self, other):
        if not isinstance(other, Lecturer):
            return 'Not a lecturer'
        return self.average_grade() <= other.average_grade()

class Reviewer(Mentor):
    def rate_hw(self, student, course, grade):
        if (isinstance(student, Student) and
            course in self.courses_attached and
            course in student.courses_in_progress):

            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'

class Student:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def average_grade(self):
        if not self.grades:
            return 0
        all_grades = []
        for grades_list in self.grades.values():
            all_grades.extend(grades_list)
        return sum(all_grades) / len(all_grades)

    def rate_lecturer(self, lecturer, course, grade):
        if (isinstance(lecturer, Lecturer) and
            course in lecturer.courses_attached and
            course in self.courses_in_progress and 1 <= grade <= 10):

            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else:
            return 'Ошибка'

    def __str__(self):
        in_progress = ', '.join(self.courses_in_progress) if self.courses_in_progress else "Нет курсов"
        finished = ', '.join(self.finished_courses) if self.finished_courses else "Нет курсов"
        return f"Имя: {self.name}\nФамилия: {self.surname}\nСредняя оценка за домашние задания: {self.average_grade():.1f}\nКурсы в процессе изучения: {in_progress}\nЗавершенные курсы: {finished}"

    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade() < other.average_grade()

    def __le__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade() <= other.average_grade()

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade() == other.average_grade()


    ## HOME WORK 4

    class Mentor:
        def __init__(self, name, surname):
            self.name = name
            self.surname = surname
            self.courses_attached = []

        def __str__(self):
            return f"Имя: {self.name}\nФамилия: {self.surname}"

    class Lecturer(Mentor):
        def __init__(self, name, surname):
            super().__init__(name, surname)
            self.grades = {}

        def average_grade(self):
            if not self.grades:
                return 0
            all_grades = []
            for grades_list in self.grades.values():
                all_grades.extend(grades_list)
            return sum(all_grades) / len(all_grades)

        def __str__(self):
            base_info = super().__str__()
            return f"{base_info}\nСредняя оценка за лекции: {self.average_grade():.1f}"

        def __lt__(self, other):
            if not isinstance(other, Lecturer):
                return NotImplemented
            return self.average_grade() < other.average_grade()

        def __le__(self, other):
            if not isinstance(other, Lecturer):
                return NotImplemented
            return self.average_grade() <= other.average_grade()

        def __eq__(self, other):
            if not isinstance(other, Lecturer):
                return NotImplemented
            return self.average_grade() == other.average_grade()

    class Reviewer(Mentor):
        def rate_hw(self, student, course, grade):
            if (isinstance(student, Student) and
                    course in self.courses_attached and
                    course in student.courses_in_progress):

                if course in student.grades:
                    student.grades[course] += [grade]
                else:
                    student.grades[course] = [grade]
            else:
                return 'Ошибка'

    class Student:
        def __init__(self, name, surname):
            self.name = name
            self.surname = surname
            self.finished_courses = []
            self.courses_in_progress = []
            self.grades = {}

        def average_grade(self):
            if not self.grades:
                return 0
            all_grades = []
            for grades_list in self.grades.values():
                all_grades.extend(grades_list)
            return sum(all_grades) / len(all_grades)

        def rate_lecturer(self, lecturer, course, grade):
            if (isinstance(lecturer, Lecturer) and
                    course in lecturer.courses_attached and
                    course in self.courses_in_progress and 1 <= grade <= 10):

                if course in lecturer.grades:
                    lecturer.grades[course] += [grade]
                else:
                    lecturer.grades[course] = [grade]
            else:
                return 'Ошибка'

        def __str__(self):
            in_progress = ', '.join(self.courses_in_progress) if self.courses_in_progress else "Нет курсов"
            finished = ', '.join(self.finished_courses) if self.finished_courses else "Нет курсов"
            return f"Имя: {self.name}\nФамилия: {self.surname}\nСредняя оценка за домашние задания: {self.average_grade():.1f}\nКурсы в процессе изучения: {in_progress}\nЗавершенные курсы: {finished}"

        def __lt__(self, other):
            if not isinstance(other, Student):
                return NotImplemented
            return self.average_grade() < other.average_grade()

        def __le__(self, other):
            if not isinstance(other, Student):
                return NotImplemented
            return self.average_grade() <= other.average_grade()

        def __eq__(self, other):
            if not isinstance(other, Student):
                return NotImplemented
            return self.average_grade() == other.average_grade()

    # ФУНКЦИИ ДЛЯ ПОДСЧЕТА СРЕДНИХ ОЦЕНОК
    def average_student_grade_by_course(students, course_name):
        """Подсчет средней оценки студентов по курсу"""
        all_grades = []
        for student in students:
            if course_name in student.grades:
                all_grades.extend(student.grades[course_name])

        if not all_grades:
            return 0
        return sum(all_grades) / len(all_grades)

    def average_lecturer_grade_by_course(lecturers, course_name):
        """Подсчет средней оценки лекторов по курсу"""
        all_grades = []
        for lecturer in lecturers:
            if course_name in lecturer.grades:
                all_grades.extend(lecturer.grades[course_name])

        if not all_grades:
            return 0
        return sum(all_grades) / len(all_grades)