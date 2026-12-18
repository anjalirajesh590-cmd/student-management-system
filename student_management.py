import mysql.connector

try:
    con = mysql.connector.connect(
        host="localhost",
        user="root",
        password="anjalirajesh",
        database="student_db"
    )

    cur = con.cursor()

    def insert_student():
        sid = int(input("Enter Student ID: "))
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        course = input("Enter Course: ")
        mark = float(input("Enter Mark: "))

        sql = "INSERT INTO students VALUES (%s,%s,%s,%s,%s)"
        cur.execute(sql, (sid, name, age, course, mark))
        con.commit()
        print("Student inserted successfully!")

    def display_students():
        cur.execute("SELECT * FROM students")
        for row in cur.fetchall():
            print(row)

    def search_student():
        sid = int(input("Enter Student ID: "))
        cur.execute(
            "SELECT * FROM students WHERE student_id=%s",
            (sid,)
        )
        result = cur.fetchone()

        if result:
            print(result)
        else:
            print("Student not found")

    def update_mark():
        sid = int(input("Enter Student ID: "))
        mark = float(input("Enter New Mark: "))

        cur.execute(
            "UPDATE students SET mark=%s WHERE student_id=%s",
            (mark, sid)
        )
        con.commit()
        print(cur.rowcount, "record(s) updated")

    def delete_student():
        sid = int(input("Enter Student ID: "))
        cur.execute(
            "DELETE FROM students WHERE student_id=%s",
            (sid,)
        )
        con.commit()

        if cur.rowcount:
            print("Student deleted")
        else:
            print("Student not found")

    def above_80():
        cur.execute(
            "SELECT name, mark FROM students WHERE mark > 80"
        )
        for row in cur.fetchall():
            print(row)

    def course_count():
        cur.execute(
            "SELECT course, COUNT(*) FROM students GROUP BY course"
        )
        for row in cur.fetchall():
            print(row)

    def second_highest():
        cur.execute(
            "SELECT DISTINCT mark FROM students "
            "ORDER BY mark DESC LIMIT 1 OFFSET 1"
        )
        result = cur.fetchone()

        if result:
            print("Second highest mark:", result[0])
        else:
            print("Second highest mark does not exist")

    while True:
        print("\n--- STUDENT MANAGEMENT SYSTEM ---")
        print("1. Insert Student")
        print("2. Display Students")
        print("3. Search Student")
        print("4. Update Mark")
        print("5. Delete Student")
        print("6. Students Above 80")
        print("7. Count Students in Each Course")
        print("8. Second Highest Mark")
        print("9. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            insert_student()
        elif choice == '2':
            display_students()
        elif choice == '3':
            search_student()
        elif choice == '4':
            update_mark()
        elif choice == '5':
            delete_student()
        elif choice == '6':
            above_80()
        elif choice == '7':
            course_count()
        elif choice == '8':
            second_highest()
        elif choice == '9':
            break
        else:
            print("Invalid choice")

    cur.close()
    con.close()

except mysql.connector.Error as e:
    print("Database Error:", e)