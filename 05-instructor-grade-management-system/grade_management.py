# Instructor Grade Management System

# Section of code that prints each student's name from a list
classes = [["Alice", "Ben"], ["Chloe", "David"]]

# Sets the starting class value
classIdentifyingNumber = 1

# Prints the class number and each student in that class
for students in classes:

    print(f"Class: {classIdentifyingNumber}")

    # Prints the name of each student individually from the provided list separated by class
    for StudentName in students:
        print(StudentName)

    # Updates the class value to identify a new class number
    classIdentifyingNumber += 1

    # Updated loop in order to calculate average for each student in class
    for StudentName in students:
        print(f"Beginning to calculate grade for {StudentName}")

        # Presents the final totals to zero
        FinalCalculatedGrade = 0
        Number_of_Graded_Assignments = 0

        # Nested while loop that asks for graded assignments
        while True:
            Student_Graded_Assignments = input(
                f"Please enter assignment grade for {StudentName} or 'done' to complete grading: ")

            # Ends the while loop when the instructor enters the done command regardless of case
            if Student_Graded_Assignments.capitalize() == "Done":
                break

            # Ensures that the converts the input from the instructor into a numerical format
            Student_Graded_Assignments = float(Student_Graded_Assignments)

            # Identifies any invalid scores and asks for entry of score of entry or finish command
            if Student_Graded_Assignments < 0 or Student_Graded_Assignments > 100:
                print("The score you entered is not a valid entry. Please try again or type done to finish")
                continue

            # Updates the running totals to calculate the final grade for each student
            FinalCalculatedGrade += Student_Graded_Assignments
            Number_of_Graded_Assignments += 1

        # Once the while loop ends displays the students class average
        if Number_of_Graded_Assignments > 0:
            StudentClassAverage = FinalCalculatedGrade / Number_of_Graded_Assignments

            print(f"{StudentName} has a class average of {StudentClassAverage} after completing "
                  f"{Number_of_Graded_Assignments} assignments.")
        else:
            print(f"{StudentName} has no class average since no grades were entered.")
