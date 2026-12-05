class Admin:
    def __init__(self, name):
        self.name = name
        self.admin_status = "ACTIVE"

class Student:
    def __init__(self, student_id, name):
        self.student_id = student_id
        self.name = name
        self.limit = 4
        self.courses = []

    def register_course(self, course):
        if len(self.courses) < self.limit:
            self.courses.append(course)

    def drop_course(self, course):
        if course in self.courses:
            self.courses.remove(course)

    def display_student(self):
        print(f""""
        ===== Student Display =====
            Student ID: {self.student_id}
            Student Name: {self.name}
            Student Course Capacity: {self.limit}
            Courses: 
        """)

        for course in self.courses:
            print(course.title) 

class Course:
    def __init__(self, title):
        self.title = title
        self.status = "ACTIVE"
        self.limit = 8
        self.registered_students = []
        self.waiting_list = []

    def display_course(self):
        print(f"""
        ===== Course Display =====
            Title: {self.title}
            Status: {self.status}
            Course Capacity: {self.limit}
            No Of Active Students: {len(self.registered_students)}
            Registered Students:
        """)
        for student in self.registered_students:
            print(student.student_id)
            print(student.name)

        print(f"Course Waiting List:")
        for student in self.waiting_list:
            print(student.student_id)
            print(student.name)

    def register_class(self, student):
        if student in self.registered_students:
            return "already_registered"

        if len(self.registered_students) < self.limit:
            self.registered_students.append(student)
            if student in self.waiting_list:
                self.waiting_list.remove(student)
                return "Success"
            
            return "Success"

        if student in self.waiting_list:
            return "already_in_waiting_list"
        
        if student not in self.waiting_list:
            if len(self.registered_students) >= self.limit:
                self.waiting_list.append(student)
                return "added_to_waiting_list"

    def drop_course(self, student):
        if student in self.registered_students:
            self.registered_students.remove(student)
            return "Removed_successfully"

        if student in self.waiting_list:
            self.waiting_list.remove(student)
            return "Removed_from_waiting_list"

        return "Student_never_picked_this_course."

    def new_register(self):
        if self.status != "ACTIVE":
            return "Course is not active"
        
        max_check = len(self.waiting_list)
        check = 0

        while check < max_check:
            student = self.waiting_list[0]

            if len(self.registered_students) >= self.limit:
                return

            if len(student.courses) >= student.limit:
                self.waiting_list.remove(student)
                self.waiting_list.append(student)
                check += 1
                continue

            self.waiting_list.remove(student)
            self.registered_students.append(student)
            student.register_course(self)

            return "Student successfully registered from waiting list."

        return "No waiting student can currently be registered."
 
    def disable_course(self):
        if self.status == "ACTIVE":
            self.status = "DISABLED"

    def activate_course(self):
        if self.status == "DISABLED":
            self.status = "ACTIVE"

    def pending_delete(self):
        if self.status == "ACTIVE" or self.status == "DISABLED":
            self.status = "PENDING_DELETE"
            self.waiting_list.clear()

class Management:
    def __init__(self):
        self.students = []
        self.courses = []

    def find_student(self, student_id):
        for student in self.students:
            if student_id == student.student_id:
                return student
        return None

    def find_course(self, title):
        for course in self.courses:
            if title == course.title:
                return course
        return None

    def delete_course(self, title, admin):
        if admin.admin_status != "ACTIVE":
            return "Sorry your not an admin"

        course = self.find_course(title)

        if not course:
            return "course not found"

        if len(course.registered_students) == 0:
            self.courses.remove(course)
            return "Course deleted successfully."
        
        course.pending_delete()
        return "Course on pending delete."

    def check_pending_course(self, course):
        if course.status != "PENDING_DELETE":
            return 

        if len(course.registered_students) > 0:
            return

        self.courses.remove(course)
        return "Course_removed"

    def deactivate_course(self, title, admin):
        if admin.admin_status != "ACTIVE":
            return "Your not an Admin"

        course = self.find_course(title)

        if not course:
            return "Course not found"

        if course.status == "ACTIVE":
            course.disable_course()
            return "Course has been disabled."

        if course.status == "PENDING_DELETE":
            return "Course is pending for delete.\nIt can not be disabled."

        return "Course has already been disabled"

    def activate_course(self, title, admin):
        if admin.admin_status != "ACTIVE":
            return "Your not an Admin"

        course = self.find_course(title)

        if not course:
            return "Course not found"

        if course.status == "DISABLED":
            course.activate_course()
            course.new_register()
            return "Course Actived"

        if course.status == "PENDING_DELETE":
            return "This course is about to be deleted"

        return "Course is already active."

    def add_student(self, student):
        existing_student = self.find_student(student.student_id)

        if existing_student:
            return "Student already registered"

        self.students.append(student)
        return "Student was successfully registered"

    def add_course(self, course, admin):
        if admin.admin_status != "ACTIVE":
            return "Sorry you can't perform this task.\nYour not an admin."
        
        existing_course = self.find_course(course.title)

        if existing_course:
            return "Course already exists"

        self.courses.append(course)
        return "Course has been successfully added"

    def register_course(self, student_id, title):
        student = self.find_student(student_id)
        course = self.find_course(title)

        if not student:
            return "Student not registered."

        if not course:
            return "Course does not exist."

        if course.status != "ACTIVE":
            return "Course has been diactived"

        if student in course.registered_students:
            return "Student already registered the course"

        if len(student.courses) >= student.limit:
            return "Finish your previous courses first.\nYour library is full."

        result = course.register_class(student)

        if result == "Success":
            student.register_course(course)
            return "Student is now registered successfully"

        elif result == "added_to_waiting_list":
            return "Student added to waiting list"

        elif result == "already_in_waiting_list":
            return "Student already added to waiting list"

        else:
            return "Student Already registered" 

    def drop_course(self, student_id, title):
        student = self.find_student(student_id)
        course = self.find_course(title)

        if not student:
            return "Student can not drop a course.. Student not in system."

        if not course:
            return "Course can not be dropped.. Course does not exist."

        result = course.drop_course(student)

        if result == "Removed_successfully":
            student.drop_course(course)

            pending_result = self.check_pending_course(course)

            if pending_result != "Course_removed":
                course.new_register()

            return "Course has been dropped."

        elif result == "Removed_from_waiting_list":
            return "Course has been dropped."

        else:
            return "Student never registered to this course."

    def display_student(self, student):
        student.display_student()

    def display_course(self, course, admin):
        if admin.admin_status != "ACTIVE":
            return "Your not an Admin"
        
        course.display_course()

# =======================================================
#                  CREATING OBJECTS
# =======================================================

# ADMINS
admin1 = Admin("Mercy")
admin2 = Admin("Frank")

# STUDENTS
student1 = Student("S001", "Peter")
student2 = Student("S002", "Mirriam")
student3 = Student("S003", "Naomi")
student4 = Student("S004", "Bridget")
student5 = Student("S005", "James")
student6 = Student("S006", "Atupere")
student7 = Student("S007", "Glethu")
student8 = Student("S008", "Bashiru")
student9 = Student("S009", "Marry")
student10 = Student("S010", "John")

# COURSES
course1 = Course("Python")
course2 = Course("Networking")
course3 = Course("Javascript")
course4 = Course("Linux")
course5 = Course("AWS Cloud")
course6 = Course("Dart")
course7 = Course("C_Programming")
course8 = Course("C_Plus_Plus")

# MANAGEMENT
management = Management()


# =======================================================
#                  TEST 1 - ADD STUDENTS
# =======================================================

print("\n========== ADD STUDENTS ==========")

print(management.add_student(student1))
print(management.add_student(student2))
print(management.add_student(student3))
print(management.add_student(student4))
print(management.add_student(student5))
print(management.add_student(student6))
print(management.add_student(student7))
print(management.add_student(student8))
print(management.add_student(student9))
print(management.add_student(student10))


# =======================================================
#                  TEST 2 - DUPLICATE STUDENT
# =======================================================

print("\n========== DUPLICATE STUDENT ==========")

print(management.add_student(student1))


# =======================================================
#                  TEST 3 - ADD COURSES
# =======================================================

print("\n========== ADD COURSES ==========")

print(management.add_course(course1, admin1))
print(management.add_course(course2, admin1))
print(management.add_course(course3, admin1))
print(management.add_course(course4, admin1))
print(management.add_course(course5, admin1))
print(management.add_course(course6, admin1))
print(management.add_course(course7, admin1))
print(management.add_course(course8, admin1))


# =======================================================
#                  TEST 4 - DUPLICATE COURSE
# =======================================================

print("\n========== DUPLICATE COURSE ==========")

print(management.add_course(course1, admin1))


# =======================================================
#                  TEST 5 - NORMAL REGISTRATION
# =======================================================

print("\n========== NORMAL REGISTRATION ==========")

print(management.register_course("S001", "Python"))
print(management.register_course("S002", "Python"))

print("\nPeter's courses:")
student1.display_student()

print("\nPython registered students:")
course1.display_course()

# =======================================================
#                  TEST 6 - DUPLICATE REGISTRATION
# =======================================================

print("\n========== DUPLICATE REGISTRATION ==========")

print(management.register_course("S001", "Python"))


# =======================================================
#                  TEST 7 - STUDENT COURSE LIMIT
# =======================================================

print("\n========== STUDENT COURSE LIMIT ==========")

print(management.register_course("S001", "Networking"))
print(management.register_course("S001", "Javascript"))
print(management.register_course("S001", "Linux"))

# Peter should now have 4 courses.

student1.display_student()

# Fifth course should fail.
print(management.register_course("S001", "AWS Cloud"))


# =======================================================
#                  TEST 8 - FILL PYTHON
# =======================================================

print("\n========== FILL PYTHON ==========")

print(management.register_course("S003", "Python"))
print(management.register_course("S004", "Python"))
print(management.register_course("S005", "Python"))
print(management.register_course("S006", "Python"))
print(management.register_course("S007", "Python"))
print(management.register_course("S008", "Python"))

print("Registered:", len(course1.registered_students))
print("Waiting:", len(course1.waiting_list))


# =======================================================
#                  TEST 9 - WAITING LIST
# =======================================================

print("\n========== WAITING LIST ==========")

print(management.register_course("S009", "Python"))
print(management.register_course("S010", "Python"))

print("Registered:", len(course1.registered_students))
print("Waiting:", len(course1.waiting_list))

print("Waiting list:")
for waiting_student in course1.waiting_list:
    print(waiting_student.name)


# =======================================================
#             TEST 10 - DUPLICATE WAITING LIST
# =======================================================

print("\n========== DUPLICATE WAITING LIST ==========")

print(management.register_course("S009", "Python"))

print("Waiting:", len(course1.waiting_list))


# =======================================================
#             TEST 11 - DROP + AUTO PROMOTION
# =======================================================

print("\n========== DROP + AUTO PROMOTION ==========")

print(management.drop_course("S003", "Python"))

print("Registered:", len(course1.registered_students))
print("Waiting:", len(course1.waiting_list))

print("\nMarry:")
student9.display_student()

print("\nRemaining waiting students:")
for waiting_student in course1.waiting_list:
    print(waiting_student.name)


# =======================================================
#             TEST 12 - LEAVE WAITING LIST
# =======================================================

print("\n========== REMOVE FROM WAITING LIST ==========")

print(management.drop_course("S010", "Python"))

print("Waiting:", len(course1.waiting_list))


# =======================================================
#             TEST 13 - DROP UNREGISTERED COURSE
# =======================================================

print("\n========== DROP UNREGISTERED COURSE ==========")

print(management.drop_course("S010", "Linux"))


# =======================================================
#             TEST 14 - NONEXISTENT STUDENT
# =======================================================

print("\n========== NONEXISTENT STUDENT ==========")

print(management.register_course("S999", "Python"))
print(management.drop_course("S999", "Python"))


# =======================================================
#             TEST 15 - NONEXISTENT COURSE
# =======================================================

print("\n========== NONEXISTENT COURSE ==========")

print(management.register_course("S010", "Java"))
print(management.drop_course("S010", "Java"))


# =======================================================
#             TEST 16 - DISABLE COURSE
# =======================================================

print("\n========== DISABLE COURSE ==========")

print(management.deactivate_course("Networking", admin1))

print("Networking status:", course2.status)

print(management.register_course("S010", "Networking"))


# =======================================================
#             TEST 17 - DISABLE AGAIN
# =======================================================

print("\n========== DISABLE AGAIN ==========")

print(management.deactivate_course("Networking", admin1))


# =======================================================
#             TEST 18 - ACTIVATE COURSE
# =======================================================

print("\n========== ACTIVATE COURSE ==========")

print(management.activate_course("Networking", admin1))

print("Networking status:", course2.status)

print(management.register_course("S010", "Networking"))


# =======================================================
#             TEST 19 - INACTIVE ADMIN
# =======================================================

print("\n========== INACTIVE ADMIN ==========")

admin2.admin_status = "INACTIVE"

test_course = Course("SQL")

print(management.add_course(test_course, admin2))
print(management.deactivate_course("Linux", admin2))
print(management.delete_course("Javascript", admin2))


# =======================================================
#             TEST 20 - IMMEDIATE COURSE DELETE
# =======================================================

print("\n========== IMMEDIATE DELETE ==========")

# Dart should have no registered students.
print(management.delete_course("Dart", admin1))

print("Find Dart:")
print(management.find_course("Dart"))


# =======================================================
#             TEST 21 - PENDING DELETE SETUP
# =======================================================

print("\n========== PENDING DELETE ==========")

print(management.register_course("S009", "C_Programming"))
print(management.register_course("S010", "C_Programming"))

print(management.delete_course("C_Programming", admin1))

print("Course status:", course7.status)

print("Registered students:", len(course7.registered_students))


# =======================================================
#        TEST 22 - REGISTER INTO PENDING DELETE
# =======================================================

print("\n========== REGISTER INTO PENDING DELETE ==========")

print(management.register_course("S008", "C_Programming"))


# =======================================================
#        TEST 23 - FIRST STUDENT LEAVES PENDING
# =======================================================

print("\n========== FIRST STUDENT LEAVES ==========")

print(management.drop_course("S009", "C_Programming"))

print("Course should still exist:")

found_course = management.find_course("C_Programming")

if found_course:
    print(found_course.title)
    print("Status:", found_course.status)
    print("Students remaining:", len(found_course.registered_students))
else:
    print("ERROR: Course was removed too early.")


# =======================================================
#        TEST 24 - FINAL STUDENT LEAVES PENDING
# =======================================================

print("\n========== FINAL STUDENT LEAVES ==========")

print(management.drop_course("S010", "C_Programming"))

print("Course should now be gone:")

found_course = management.find_course("C_Programming")

if found_course:
    print("ERROR: Course still exists:", found_course.title)
else:
    print("SUCCESS: C_Programming has been completely deleted.")

# =======================================================
#                  FINAL STATE
# =======================================================

print("\n========== FINAL COURSES ==========")

for current_course in management.courses:
    print(
        current_course.title,
        "|",
        current_course.status,
        "| Registered:",
        len(current_course.registered_students),
        "| Waiting:",
        len(current_course.waiting_list)
    )


print("\n========== FINAL STUDENTS ==========")

for current_student in management.students:
    print(
        current_student.student_id,
        "-",
        current_student.name,
        "- Courses:",
        len(current_student.courses)
    )