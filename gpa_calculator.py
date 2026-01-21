# GPA Calculator Application

# Grade point mapping
grade_points = {
    "A": 5,
    "B": 4,
    "C": 3,
    "D": 2,
    "E": 1,
    "F": 0
}

def calculate_gpa():
    print("=== GPA CALCULATOR ===")
    num_courses = int(input("Enter number of courses: "))

    total_quality_points = 0
    total_credit_units = 0

    for i in range(num_courses):
        print("\nCourse", i+1)
        course_name = input("Enter course name: ")
        credit_unit = int(input("Enter credit unit: "))
        grade = input("Enter grade (A-F): ").upper()

        if grade not in grade_points:
            print("Invalid grade. Please enter A, B, C, D, E, or F.")
            return

        point = grade_points[grade]
        quality_points = point * credit_unit

        total_quality_points += quality_points
        total_credit_units += credit_unit

    gpa = total_quality_points / total_credit_units

    print("\n=== RESULT ===")
    print("Total Credit Units:", total_credit_units)
    print("Total Quality Points:", total_quality_points)
    print("Your GPA is:", round(gpa, 2))

# Run the application
calculate_gpa()