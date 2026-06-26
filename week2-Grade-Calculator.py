# Grade Calculator
# Week 2 Project — Conditionals, Lists, and Loops
# Author: [Prasnhu Dwivedi]
# Description: Collects student marks for 3 subjects, calculates grades,
#              stores results, and displays statistics and a formatted table.

import os

# ─── Grading functions ─────────────────────────────────────────────────────

def get_grade(average):
    """Return letter grade based on average mark using if/elif/else."""
    if average >= 90:
        return 'A'
    elif average >= 80:
        return 'B'
    elif average >= 70:
        return 'C'
    elif average >= 60:
        return 'D'
    else:
        return 'F'


def get_comment(grade):
    """Return a personalized comment based on the grade."""
    comments = {
        'A': 'Outstanding performance — keep up the excellent work!',
        'B': 'Good work — a little more effort and you can reach the top.',
        'C': 'Average performance — focus on weak areas to improve.',
        'D': 'Below average — more consistent study habits needed.',
        'F': 'Needs significant improvement — consider seeking extra help.',
    }
    return comments[grade]

# ─── Input helpers ─────────────────────────────────────────────────────────

def get_positive_int(prompt):
    """Validate that the user enters a positive integer (while loop)."""
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            print("  Please enter a number greater than 0.")
        except ValueError:
            print("  Invalid input — please enter a whole number.")


def get_mark(subject):
    """Validate that a mark is between 0 and 100 (while loop + try/except)."""
    while True:
        try:
            mark = float(input(f"  {subject} mark (0–100): "))
            if 0 <= mark <= 100:
                return mark
            print("  Mark must be between 0 and 100.")
        except ValueError:
            print("  Invalid input — please enter a number.")

# ─── Display helpers ────────────────────────────────────────────────────────

def display_table(results):
    """Print a formatted table of all student results."""
    col = [20, 8, 8, 8, 10, 6, 8]
    header = (
        f"{'Name':<{col[0]}} {'Math':>{col[1]}} {'English':>{col[2]}}"
        f" {'Science':>{col[3]}} {'Average':>{col[4]}} {'Grade':>{col[5]}}"
        f"  Comment"
    )
    divider = '-' * 90
    print('\n' + divider)
    print(header)
    print(divider)
    for r in results:
        print(
            f"{r['name']:<{col[0]}} {r['marks'][0]:>{col[1]}.1f}"
            f" {r['marks'][1]:>{col[2]}.1f} {r['marks'][2]:>{col[3]}.1f}"
            f" {r['average']:>{col[4]}.1f} {r['grade']:>{col[5]}}"
            f"  {r['comment']}"
        )
    print(divider)


def display_statistics(results):
    """Calculate and print class-level statistics."""
    averages = [r['average'] for r in results]
    class_avg = sum(averages) / len(averages)
    highest   = max(averages)
    lowest    = min(averages)
    top       = next(r for r in results if r['average'] == highest)
    bottom    = next(r for r in results if r['average'] == lowest)
    pass_rate = sum(1 for r in results if r['grade'] != 'F') / len(results) * 100

    grade_dist = {}
    for r in results:
        grade_dist[r['grade']] = grade_dist.get(r['grade'], 0) + 1

    print('\n=== CLASS STATISTICS ===')
    print(f"  Total students : {len(results)}")
    print(f"  Class average  : {class_avg:.1f}")
    print(f"  Highest mark   : {highest:.1f} ({top['name']})")
    print(f"  Lowest mark    : {lowest:.1f} ({bottom['name']})")
    print(f"  Pass rate      : {pass_rate:.0f}%")
    print('\n  Grade distribution:')
    for grade in ['A', 'B', 'C', 'D', 'F']:
        count = grade_dist.get(grade, 0)
        bar = '█' * count
        print(f"    {grade}: {bar} ({count})")

# ─── Search feature ─────────────────────────────────────────────────────────

def search_student(results):
    """Search for a student by name."""
    query = input("\nEnter student name to search: ").strip().lower()
    matches = [r for r in results if query in r['name'].lower()]
    if not matches:
        print(f"  No students found matching '{query}'.")
    else:
        for r in matches:
            print(f"\n  Name    : {r['name']}")
            print(f"  Marks   : Math={r['marks'][0]}, English={r['marks'][1]}, Science={r['marks'][2]}")
            print(f"  Average : {r['average']:.1f}")
            print(f"  Grade   : {r['grade']}")
            print(f"  Comment : {r['comment']}")

# ─── Save to file ────────────────────────────────────────────────────────────

def save_to_file(results):
    """Save results to a CSV file."""
    filename = input("Enter filename (without extension): ").strip() or 'grade_results'
    filename = filename + '.csv'
    try:
        with open(filename, 'w') as f:
            f.write('Name,Math,English,Science,Average,Grade,Comment\n')
            for r in results:
                f.write(
                    f"{r['name']},{r['marks'][0]},{r['marks'][1]},"
                    f"{r['marks'][2]},{r['average']:.1f},{r['grade']},"
                    f"\"{r['comment']}\"\n"
                )
        print(f"  Results saved to '{filename}'.")
    except IOError as e:
        print(f"  Error saving file: {e}")

# ─── Main program ────────────────────────────────────────────────────────────

def main():
    print('=' * 50)
    print('      STUDENT GRADE CALCULATOR')
    print('=' * 50)

    # Empty lists to store student data (list operations)
    names   = []
    marks   = []
    results = []  # list of dicts

    # Validate number of students (while loop)
    num_students = get_positive_int('\nHow many students? ')

    # Collect data with a for loop
    print(f'\nEntering data for {num_students} student(s):\n')
    for i in range(num_students):
        print(f'--- Student {i + 1} of {num_students} ---')
        name = input('  Student name: ').strip()
        while not name:
            print('  Name cannot be empty.')
            name = input('  Student name: ').strip()

        student_marks = [
            get_mark('Math'),
            get_mark('English'),
            get_mark('Science'),
        ]

        # Store in lists
        names.append(name)
        marks.append(student_marks)

        # Calculate results
        average = sum(student_marks) / len(student_marks)
        grade   = get_grade(average)
        comment = get_comment(grade)

        results.append({
            'name':    name,
            'marks':   student_marks,
            'average': round(average, 1),
            'grade':   grade,
            'comment': comment,
        })
        print(f'  Added: avg={average:.1f}, grade={grade}\n')

    # Menu system
    while True:
        print('\n=== MENU ===')
        print('  1. View results table')
        print('  2. View class statistics')
        print('  3. Search for a student')
        print('  4. Save results to file')
        print('  5. Exit')

        choice = input('\nChoose an option (1–5): ').strip()

        if choice == '1':
            display_table(results)
        elif choice == '2':
            display_statistics(results)
        elif choice == '3':
            search_student(results)
        elif choice == '4':
            save_to_file(results)
        elif choice == '5':
            print('\nGoodbye!')
            break
        else:
            print('  Invalid choice — please enter 1 to 5.')


if __name__ == '__main__':
    main()