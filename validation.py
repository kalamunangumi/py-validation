# Assignment link: https://moringa.instructure.com/courses/1379/files/622200?module_item_id=241972

# Submission link: https://moringa.instructure.com/courses/1379/assignments/86648?module_item_id=241973

import re

# def student_grade_manager():
#     students = {}
#     total_score = 0
    
#     while True:
#         name = input("Enter the name of the student (or 'exit' to finish): ")
#         if name.lower() == 'exit':
#             break
#         try:
#             grade = int(input("Enter the grade ..."))
#         except ValueError:
#             print("Invalid input. Please enter a numeric grade.")
#             continue

#         students[name] = grade
    
#     # handle empty input
#     if not students:
#         print("No students entered.")
#         return

#     # total score
#     total_score = sum(students.values()) 
#     print(total_score)
        
#     #highest score
#     highest_score = max(students.values())
#     print(highest_score)

#     # uppercase student names 
#     uppercase_student_names = [name.upper() for name in students.keys()]
#     print(uppercase_student_names)

#     # average score
#     average_score = total_score/ len(students)    
#     print(average_score)

#     # results in clear format
#     print("\n--- Student Records ---")
#     for name, grade in students.items():
#         print(f"{name}: {grade}")
    
#     print ("\nHighest score:", highest_score)
#     print ("Average score:", average_score)
#     print ("Uppercase names:", uppercase_student_names)

def user_registration(user_value, user_params):
    if re.match(user_params, user_value):
        return "Valid"
    else:
        return "Invalid"

email_requirement = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
phone_requirement = r"^\+?1?-?\.?\s?\(?(\d{3})\)?[\s.-]?(\d{3})[\s.-]?(\d{4})$"
password_requirement = r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$"


user_email = input("Enter your email: ")
user_phone = input("Enter your phone number: ")
user_password = input("Enter your password: ")

print("Email:", user_registration(user_email, email_requirement))
print("Phone:", user_registration(user_phone, phone_requirement))
print("Password:", user_registration(user_password, password_requirement))

# if __name__ == "__main__":
#     student_grade_manager()


