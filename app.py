import streamlit as st
import pandas as pd
import json
import os
import io

# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Student Grade Management System",
    page_icon="🎓",
    layout="wide"
)

# =========================================================
# 2. CSS DESIGN
# =========================================================

st.markdown("""
<style>

.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"] {
    background-color: #f4f7fb !important;
    color: #1e293b !important;
}

h1, h2, h3, h4 {
    color: #1e3a8a !important;
}

[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li,
[data-testid="stMarkdownContainer"] strong {
    color: #334155 !important;
}

[data-testid="stCaptionContainer"],
[data-testid="stCaptionContainer"] * {
    color: #64748b !important;
}

section[data-testid="stSidebar"] {
    background-color: #e5edf9 !important;
}

section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] span,
section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] * {
    color: #1e293b !important;
}

[data-testid="stMetric"] {
    background-color: white !important;
    border: 1px solid #d7e1ef !important;
    border-radius: 12px !important;
    padding: 18px !important;
}

[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] * {
    color: #475569 !important;
}

[data-testid="stMetricValue"],
[data-testid="stMetricValue"] * {
    color: #0f172a !important;
}

.stTextInput input,
.stNumberInput input {
    background-color: white !important;
    color: #111827 !important;
    border: 1px solid #cbd5e1 !important;
}

.stTextInput label,
.stNumberInput label,
.stSelectbox label,
.stCheckbox label {
    color: #334155 !important;
}

[data-baseweb="select"] {
    background-color: white !important;
}

[data-baseweb="select"] * {
    color: #1e293b !important;
}

.stButton button {
    background-color: #2563eb !important;
    border: 1px solid #2563eb !important;
    border-radius: 8px !important;
}

.stButton button p,
.stButton button span {
    color: white !important;
}

.stDownloadButton button {
    background-color: #15803d !important;
    border: 1px solid #15803d !important;
}

.stDownloadButton button p,
.stDownloadButton button span {
    color: white !important;
}

[data-testid="stAlert"] p,
[data-testid="stAlert"] span {
    color: #1e293b !important;
}

[data-testid="stDataFrame"] {
    background-color: white !important;
}

[data-testid="stDataFrame"] * {
    color: #1e293b !important;
}

[data-testid="stForm"] {
    background-color: white !important;
    border: 1px solid #dbe3ef !important;
    border-radius: 12px !important;
    padding: 20px !important;
}

hr {
    border-color: #cbd5e1 !important;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# 3. CONSTANTS
# =========================================================

FILE_NAME = "students.json"

SUBJECTS = [
    "Tamil",
    "English",
    "Maths",
    "Science",
    "Computer Science"
]

USERNAME = "admin"
PASSWORD = "admin123"


# =========================================================
# 4. DATA MANAGEMENT
# =========================================================

def load_students():

    if not os.path.exists(FILE_NAME):
        return []

    try:

        with open(FILE_NAME, "r") as file:
            data = json.load(file)

        if isinstance(data, list):
            return data

        return []

    except (json.JSONDecodeError, FileNotFoundError):
        return []


def save_students(students):

    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)


# =========================================================
# 5. GRADE CALCULATION
# =========================================================

def calculate_grade(average):

    if average >= 90:
        return "A+"

    elif average >= 80:
        return "A"

    elif average >= 70:
        return "B"

    elif average >= 60:
        return "C"

    elif average >= 50:
        return "D"

    else:
        return "F"


# =========================================================
# 6. PREPARE STUDENT DATA
# =========================================================

def prepare_student(student):

    marks = student.get("marks", {})

    total = sum(
        float(marks.get(subject, 0))
        for subject in SUBJECTS
    )

    average = total / len(SUBJECTS)

    student["total"] = total
    student["average"] = average
    student["grade"] = calculate_grade(average)

    if "roll_no" not in student:
        student["roll_no"] = student.get("roll", "N/A")

    return student


# =========================================================
# 7. LOGIN SYSTEM
# =========================================================

def login_page():

    st.markdown(
        """
        <div style="
            text-align:center;
            padding-top:60px;
        ">
            <h1>🎓 Student Grade Management System</h1>
            <h3>Admin Login</h3>
            <p>Please login to access the application.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:

        with st.form("login_form"):

            username = st.text_input(
                "Username"
            )

            password = st.text_input(
                "Password",
                type="password"
            )

            login_button = st.form_submit_button(
                "🔐 Login",
                use_container_width=True
            )

        if login_button:

            if username == USERNAME and password == PASSWORD:

                st.session_state["logged_in"] = True

                st.success("Login successful!")

                st.rerun()

            else:

                st.error("Incorrect username or password.")


# =========================================================
# 8. AUTHENTICATION CHECK
# =========================================================

if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False


if not st.session_state["logged_in"]:

    login_page()

    st.stop()


# =========================================================
# 9. SIDEBAR NAVIGATION
# =========================================================

st.sidebar.title("🎓 Student Management")

st.sidebar.markdown(
    "### Grade Management System"
)

st.sidebar.success("Logged in as Admin")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Student Records",
        "Add Student",
        "Update Student",
        "Delete Student"
    ]
)

st.sidebar.markdown("---")

st.sidebar.info(
    "Manage student records, marks, grades "
    "and academic performance."
)

st.sidebar.markdown("---")

if st.sidebar.button(
    "🚪 Logout",
    use_container_width=True
):

    st.session_state["logged_in"] = False

    st.rerun()

st.sidebar.caption(
    "Developed using Python and Streamlit"
)
# =========================================================
# 10. DASHBOARD
# =========================================================

if page == "Dashboard":

    st.title("🎓 Student Grade Management System")

    st.markdown(
        "### Student Performance Analytics Dashboard"
    )

    students = load_students()

    for student in students:
        prepare_student(student)

    total_students = len(students)

    if total_students > 0:

        class_average = sum(
            student["average"]
            for student in students
        ) / total_students

        passed_students = sum(
            1
            for student in students
            if student["average"] >= 50
        )

        pass_rate = (
            passed_students / total_students
        ) * 100

        topper = max(
            students,
            key=lambda student: student["average"]
        )

    else:

        class_average = 0
        pass_rate = 0
        topper = None


    # METRICS

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "👨‍🎓 Total Students",
        total_students
    )

    col2.metric(
        "📊 Class Average",
        f"{class_average:.2f}"
    )

    col3.metric(
        "✅ Pass Rate",
        f"{pass_rate:.1f}%"
    )

    col4.metric(
        "🏆 Class Topper",
        topper["name"] if topper else "N/A"
    )

    st.divider()


    # TOPPER

    st.subheader("🏆 Top Performer")

    if topper:

        st.success(
            f"{topper['name']} | "
            f"Roll No: {topper['roll_no']} | "
            f"Average: {topper['average']:.2f} | "
            f"Grade: {topper['grade']}"
        )

    else:

        st.info("No students registered yet.")


    # GRADE DISTRIBUTION

    st.subheader("📊 Grade Distribution")

    if students:

        grade_order = ["A+", "A", "B", "C", "D", "F"]

        grade_counts = {
            grade: 0
            for grade in grade_order
        }

        for student in students:

            grade_counts[student["grade"]] += 1

        grade_df = pd.DataFrame({
            "Grade": grade_order,
            "Students": [
                grade_counts[grade]
                for grade in grade_order
            ]
        })

        st.bar_chart(
            grade_df.set_index("Grade")
        )

    else:

        st.info("Add students to view grade distribution.")


    # SUBJECT AVERAGES

    st.subheader("📚 Subject-wise Average Marks")

    if students:

        subject_averages = {}

        for subject in SUBJECTS:

            subject_averages[subject] = sum(
                student["marks"].get(subject, 0)
                for student in students
            ) / total_students

        subject_df = pd.DataFrame({
            "Subject": list(subject_averages.keys()),
            "Average Marks": list(subject_averages.values())
        })

        st.bar_chart(
            subject_df.set_index("Subject")
        )

    else:

        st.info("No subject data available.")


    # TOP FIVE

    st.subheader("🥇 Top 5 Students")

    if students:

        ranked_students = sorted(
            students,
            key=lambda student: student["average"],
            reverse=True
        )

        top_five = ranked_students[:5]

        top_data = []

        for rank, student in enumerate(top_five, start=1):

            top_data.append({
                "Rank": rank,
                "Roll Number": student["roll_no"],
                "Name": student["name"],
                "Total": student["total"],
                "Average": round(student["average"], 2),
                "Grade": student["grade"]
            })

        st.dataframe(
            pd.DataFrame(top_data),
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("No student records available.")


# =========================================================
# 11. STUDENT RECORDS
# =========================================================

elif page == "Student Records":

    st.title("📋 Student Records")

    students = load_students()

    for student in students:
        prepare_student(student)

    if students:

        df = pd.DataFrame(students)

        # SEARCH

        search = st.text_input(
            "🔍 Search by student name or roll number"
        )

        if search:

            df = df[
                df["name"].astype(str).str.contains(
                    search,
                    case=False,
                    na=False
                )
                |
                df["roll_no"].astype(str).str.contains(
                    search,
                    case=False,
                    na=False
                )
            ]

        # TABLE

        st.dataframe(
            df[
                [
                    "roll_no",
                    "name",
                    "total",
                    "average",
                    "grade"
                ]
            ],
            use_container_width=True,
            hide_index=True
        )


        # INDIVIDUAL DETAILS

        st.subheader("Individual Student Details")

        selected_roll = st.selectbox(
            "Select Roll Number",
            [
                str(student["roll_no"])
                for student in students
            ]
        )

        selected_student = next(
            student
            for student in students
            if str(student["roll_no"]) == selected_roll
        )

        st.markdown(
            f"### {selected_student['name']}"
        )

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Total Marks",
            selected_student["total"]
        )

        c2.metric(
            "Average",
            f"{selected_student['average']:.2f}"
        )

        c3.metric(
            "Grade",
            selected_student["grade"]
        )

        marks_df = pd.DataFrame(
            list(selected_student["marks"].items()),
            columns=["Subject", "Marks"]
        )

        st.table(marks_df)


        # REPORT DOWNLOAD

        st.subheader("📥 Download Student Reports")

        ranked_students = sorted(
            students,
            key=lambda student: student["average"],
            reverse=True
        )

        report_data = []

        for rank, student in enumerate(ranked_students, start=1):

            report_data.append({
                "Rank": rank,
                "Roll Number": student["roll_no"],
                "Student Name": student["name"],
                "Tamil": student["marks"].get("Tamil", 0),
                "English": student["marks"].get("English", 0),
                "Maths": student["marks"].get("Maths", 0),
                "Science": student["marks"].get("Science", 0),
                "Computer Science": student["marks"].get("Computer Science", 0),
                "Total": student["total"],
                "Average": round(student["average"], 2),
                "Grade": student["grade"],
                "Result": "Pass" if student["average"] >= 50 else "Fail"
            })

        report_df = pd.DataFrame(report_data)

        # CSV DOWNLOAD

        csv_data = report_df.to_csv(
            index=False
        ).encode("utf-8")

        # EXCEL DOWNLOAD

        excel_buffer = io.BytesIO()

        with pd.ExcelWriter(
            excel_buffer,
            engine="openpyxl"
        ) as writer:

            report_df.to_excel(
                writer,
                sheet_name="Student Report",
                index=False
            )

        col1, col2 = st.columns(2)

        with col1:

            st.download_button(
                label="📄 Download CSV Report",
                data=csv_data,
                file_name="student_report.csv",
                mime="text/csv",
                use_container_width=True
            )

        with col2:

            st.download_button(
                label="📊 Download Excel Report",
                data=excel_buffer.getvalue(),
                file_name="student_report.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                use_container_width=True
            )

    else:

        st.warning(
            "No student records found. Add students first."
        )
        # =========================================================
# 12. ADD STUDENT
# =========================================================

elif page == "Add Student":

    st.title("➕ Add New Student")

    st.write("Enter student details and marks.")

    with st.form("add_student_form"):

        name = st.text_input("Student Name")

        st.subheader("Subject Marks")

        col1, col2 = st.columns(2)

        with col1:

            tamil = st.number_input(
                "Tamil", 0, 100, 0
            )

            english = st.number_input(
                "English", 0, 100, 0
            )

            maths = st.number_input(
                "Maths", 0, 100, 0
            )

        with col2:

            science = st.number_input(
                "Science", 0, 100, 0
            )

            computer = st.number_input(
                "Computer Science", 0, 100, 0
            )

        submitted = st.form_submit_button(
            "➕ Add Student",
            use_container_width=True
        )

    if submitted:

        if not name.strip():

            st.error("Please enter the student's name.")

        else:

            students = load_students()

            existing_rolls = []

            for student in students:

                roll = student.get(
                    "roll_no",
                    student.get("roll", 100)
                )

                try:
                    existing_rolls.append(int(roll))
                except (ValueError, TypeError):
                    pass

            new_roll = max(existing_rolls, default=100) + 1

            marks = {
                "Tamil": tamil,
                "English": english,
                "Maths": maths,
                "Science": science,
                "Computer Science": computer
            }

            total = sum(marks.values())

            average = total / 5

            grade = calculate_grade(average)

            new_student = {
                "roll_no": new_roll,
                "name": name.strip(),
                "marks": marks,
                "total": total,
                "average": average,
                "grade": grade
            }

            # Prevent accidentally adding the exact same student record twice

            duplicate_exists = any(
                student.get("name", "").strip().casefold() == name.strip().casefold()
                and student.get("marks", {}) == marks
                for student in students
            )

            if duplicate_exists:

                st.warning(
                    "This student with the same name and marks already exists. "
                    "Please check Student Records before adding again."
                )

            else:

                students.append(new_student)

                save_students(students)

                st.success(
                    f"Student {name} added successfully!"
                )

                st.write(f"Roll Number: {new_roll}")

                st.write(f"Total Marks: {total}/500")

                st.write(f"Average: {average:.2f}")

                st.write(f"Grade: {grade}")

                st.rerun()


# =========================================================
# 13. UPDATE STUDENT
# =========================================================

elif page == "Update Student":

    st.title("✏️ Update Student Marks")

    students = load_students()

    for student in students:
        prepare_student(student)

    if students:

        selected_roll = st.selectbox(
            "Select Student Roll Number",
            [
                str(student["roll_no"])
                for student in students
            ]
        )

        student = next(
            s
            for s in students
            if str(s["roll_no"]) == selected_roll
        )

        st.write(
            f"Updating marks for: {student['name']}"
        )

        with st.form("update_student_form"):

            col1, col2 = st.columns(2)

            with col1:

                tamil = st.number_input(
                    "Tamil",
                    0, 100,
                    int(student["marks"].get("Tamil", 0))
                )

                english = st.number_input(
                    "English",
                    0, 100,
                    int(student["marks"].get("English", 0))
                )

                maths = st.number_input(
                    "Maths",
                    0, 100,
                    int(student["marks"].get("Maths", 0))
                )

            with col2:

                science = st.number_input(
                    "Science",
                    0, 100,
                    int(student["marks"].get("Science", 0))
                )

                computer = st.number_input(
                    "Computer Science",
                    0, 100,
                    int(student["marks"].get("Computer Science", 0))
                )

            update_button = st.form_submit_button(
                "💾 Update Marks",
                use_container_width=True
            )

        if update_button:

            student["marks"] = {
                "Tamil": tamil,
                "English": english,
                "Maths": maths,
                "Science": science,
                "Computer Science": computer
            }

            prepare_student(student)

            save_students(students)

            st.success("Student marks updated successfully!")

            st.rerun()

    else:

        st.warning("No students available to update.")


# =========================================================
# 14. DELETE STUDENT
# =========================================================

elif page == "Delete Student":

    st.title("🗑️ Delete Student")

    students = load_students()

    if students:

        selected_roll = st.selectbox(
            "Select Student Roll Number",
            [
                str(student.get("roll_no", student.get("roll", "N/A")))
                for student in students
            ]
        )

        student = next(
            s
            for s in students
            if str(s.get("roll_no", s.get("roll", "N/A")))
            == selected_roll
        )

        st.warning(
            f"Selected student: {student['name']}"
        )

        confirm = st.checkbox(
            "I confirm that I want to delete this student."
        )

        if st.button(
            "🗑️ Delete Student",
            use_container_width=True
        ):

            if confirm:

                students = [
                    s
                    for s in students
                    if str(s.get("roll_no", s.get("roll", "N/A")))
                    != selected_roll
                ]

                save_students(students)

                st.success("Student deleted successfully!")

                st.rerun()

            else:

                st.error("Please confirm before deleting.")

    else:

        st.warning("No students available to delete.")