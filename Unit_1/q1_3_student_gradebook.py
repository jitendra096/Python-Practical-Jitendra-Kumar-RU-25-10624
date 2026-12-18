# Name: Himanshu Kumar
# Roll Number: RU-25-10585
# Unit: 1
# Question Number: 1.3 - Immutable Student Gradebook Analytics

SUBJECTS = ("Math", "Physics", "CS", "English")


def assign_grade(percentage: float) -> str:
    if percentage >= 90:
        return "A"
    elif percentage >= 75:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 40:
        return "D"
    return "F"


def main():
    print("=" * 65)
    print("  IMMUTABLE STUDENT GRADEBOOK ANALYTICS")
    print("=" * 65)

    choice = input("Use sample data of 5 students? (y/n): ").strip().lower()
    if choice == "n":
        n = int(input("Enter number of students: "))
        records = []
        for i in range(n):
            print(f"\nStudent {i + 1}:")
            roll = input("  Roll No: ").strip()
            name = input("  Name: ").strip()
            marks = tuple(float(input(f"  {subj} marks (0-100): ")) for subj in SUBJECTS)
            records.append((roll, name, marks))
        students = tuple(records)
    else:
        students = (
            ("RU-25-101", "Aarav Sharma", (92, 88, 95, 84)),
            ("RU-25-102", "Priya Verma", (78, 82, 85, 90)),
            ("RU-25-103", "Rohan Das", (55, 62, 70, 58)),
            ("RU-25-104", "Sneha Patel", (95, 91, 98, 93)),
            ("RU-25-105", "Kabir Singh", (35, 48, 52, 60)),
        )

    print(f"\n{'Roll No':<12}{'Name':<18}{'Total':<8}{'Percent':<10}{'Grade':<6}")
    print("-" * 54)

    analytics = []
    passed_all_count = 0
    subject_totals = [0.0] * len(SUBJECTS)

    for roll_no, name, marks in students:
        m1, m2, m3, m4 = marks
        total = m1 + m2 + m3 + m4
        percentage = total / len(SUBJECTS)
        grade = assign_grade(percentage)

        if all(m >= 40 for m in marks):
            passed_all_count += 1

        for idx, m in enumerate(marks):
            subject_totals[idx] += m

        analytics.append((roll_no, name, total, percentage, grade))
        print(f"{roll_no:<12}{name:<18}{total:<8.1f}{percentage:<10.2f}{grade:<6}")

    # Class topper & lowest scorer
    topper = max(analytics, key=lambda x: x[3])
    lowest = min(analytics, key=lambda x: x[3])

    # Subject-wise averages
    print("\n--- SUBJECT-WISE AVERAGES ---")
    for subj, s_total in zip(SUBJECTS, subject_totals):
        print(f"{subj:<10}: {s_total / len(students):.2f}")

    # Ranked tuple of student names
    ranked_names = tuple(
        item[1] for item in sorted(analytics, key=lambda x: x[3], reverse=True)
    )

    print("\n--- CLASS SUMMARY ---")
    print(f"Class Topper           : {topper[1]} ({topper[3]:.2f}%)")
    print(f"Lowest Scorer          : {lowest[1]} ({lowest[3]:.2f}%)")
    print(f"Passed All Subjects    : {passed_all_count}/{len(students)}")
    print(f"Ranked Names (Tuple)   : {ranked_names}")


if __name__ == "__main__":
    main()
