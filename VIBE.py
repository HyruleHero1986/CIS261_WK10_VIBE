#Jonathan Stroud
#CIS261
#WK10 VIBE Coding

class Student:
    """Store student information and calculate grade data."""

    def __init__(self, name, student_id, test1, test2, test3):
        """Initialize a student and calculate the average and grade."""
        self.name = name
        self.student_id = student_id
        self.test1 = test1
        self.test2 = test2
        self.test3 = test3
        self.average = self.calculate_average()
        self.letter_grade = self.calculate_letter_grade()

    def calculate_average(self):
        """Calculate and return the average of three test scores."""
        return (self.test1 + self.test2 + self.test3) / 3

    def calculate_letter_grade(self):
        """Calculate and return a letter grade from the average."""
        if self.average >= 90:
            return "A"
        elif self.average >= 80:
            return "B"
        elif self.average >= 70:
            return "C"
        elif self.average >= 60:
            return "D"
        else:
            return "F"


def is_escape(value):
    """Return True when the user entered ESC or the Escape character."""
    return value.strip().upper() == "ESC" or value.strip() == "\x1b"


def get_test_score(test_number):
    """Prompt until the user enters a valid test score from 0 to 100."""
    while True:
        user_input = input("Enter Test " + str(test_number) + " score: ")

        if is_escape(user_input):
            return None

        try:
            score = float(user_input)
            if score < 0 or score > 100:
                print("Score must be between 0 and 100.")
            else:
                return score
        except ValueError:
            print("Please enter a valid number.")


def add_student(students):
    """Prompt for student information and add a Student object to the list."""
    print("\n--- Add New Student ---")
    name = input("Enter student name: ")
    if is_escape(name):
        return False

    student_id = input("Enter student ID: ")
    if is_escape(student_id):
        return False

    test1 = get_test_score(1)
    if test1 is None:
        return False

    test2 = get_test_score(2)
    if test2 is None:
        return False

    test3 = get_test_score(3)
    if test3 is None:
        return False

    student = Student(name, student_id, test1, test2, test3)
    students.append(student)
    print("Student added successfully.")
    return True


def display_students(students):
    """Display all students in a formatted table."""
    if not students:
        print("\nNo student records to display.")
        return

    print("\n--- All Students ---")
    print(
        "{:<20} {:<12} {:>8} {:>8} {:>8} {:>10} {:>6}".format(
            "Name", "ID", "Test 1", "Test 2", "Test 3", "Average", "Grade"
        )
    )
    print("-" * 78)

    for student in students:
        print(
            "{:<20} {:<12} {:>8.2f} {:>8.2f} {:>8.2f} {:>10.2f} {:>6}".format(
                student.name,
                student.student_id,
                student.test1,
                student.test2,
                student.test3,
                student.average,
                student.letter_grade,
            )
        )


def search_students(students):
    """Search for students by name using a case-insensitive comparison."""
    if not students:
        print("\nNo student records to search.")
        return

    search_name = input("\nEnter student name to search: ")
    if is_escape(search_name):
        return

    matches = []
    for student in students:
        if search_name.lower() in student.name.lower():
            matches.append(student)

    if not matches:
        print("No student found with that name.")
    else:
        display_students(matches)


def display_class_statistics(students):
    """Calculate and display highest, lowest, and overall class averages."""
    if not students:
        print("\nNo student records available for statistics.")
        return

    averages = []
    for student in students:
        averages.append(student.average)

    highest = max(averages)
    lowest = min(averages)
    overall = sum(averages) / len(averages)

    print("\n--- Class Statistics ---")
    print("Highest Average: {:.2f}".format(highest))
    print("Lowest Average:  {:.2f}".format(lowest))
    print("Class Average:   {:.2f}".format(overall))


def save_students(students):
    """Save all student records to student_grades.txt."""
    try:
        file = open("student_grades.txt", "w")
        for student in students:
            line = "{}|{}|{:.2f}|{:.2f}|{:.2f}|{:.2f}|{}".format(
                student.name,
                student.student_id,
                student.test1,
                student.test2,
                student.test3,
                student.average,
                student.letter_grade,
            )
            file.write(line + "\n")
        file.close()
        print("Student records saved to student_grades.txt.")
        return True
    except OSError as error:
        print("Error saving student records:", error)
        return False


def load_students():
    """Load student records from student_grades.txt when it exists."""
    students = []

    try:
        file = open("student_grades.txt", "r")
        for line in file:
            fields = line.strip().split("|")

            if len(fields) != 7:
                print("Skipping invalid record:", line.strip())
                continue

            try:
                name = fields[0]
                student_id = fields[1]
                test1 = float(fields[2])
                test2 = float(fields[3])
                test3 = float(fields[4])

                if (
                    test1 < 0
                    or test1 > 100
                    or test2 < 0
                    or test2 > 100
                    or test3 < 0
                    or test3 > 100
                ):
                    print("Skipping record with an invalid score:", line.strip())
                    continue

                student = Student(name, student_id, test1, test2, test3)
                students.append(student)
            except ValueError:
                print("Skipping invalid record:", line.strip())

        file.close()
        print("Loaded {} student record(s).".format(len(students)))
    except FileNotFoundError:
        print("No existing student_grades.txt file found. Starting fresh.")
    except OSError as error:
        print("Error loading student records:", error)

    return students


def display_menu():
    """Display the main menu options."""
    print("\n--- Student Grade Calculator ---")
    print("1. Add New Student")
    print("2. Display All Students")
    print("3. Search Student by Name")
    print("4. View Class Statistics")
    print("5. Save and Exit")
    print("Type ESC or press Escape followed by Enter to save and exit.")


def main():
    """Control the program and process user menu selections."""
    students = load_students()

    while True:
        display_menu()
        choice = input("Enter your choice: ")

        if is_escape(choice):
            save_students(students)
            print("Goodbye!")
            break

        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            search_students(students)
        elif choice == "4":
            display_class_statistics(students)
        elif choice == "5":
            save_students(students)
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1 through 5.")


if __name__ == "__main__":
    main()
