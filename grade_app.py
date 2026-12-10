
import streamlit as st

# Function to calculate grade
def get_grade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    elif mark >= 50:
        return "E"
    else:
        return "F"


# Application title
st.title("Student Grade Manager")
st.write("Add student details and view class performance.")

# Initialize session state
if "students" not in st.session_state:
    st.session_state.students = []

# Student input form
with st.form("add_student", clear_on_submit=True):

    name = st.text_input("Student Name")

    mark = st.number_input(
        "Mark", min_value=0, max_value=100, step=1
    )

    submitted = st.form_submit_button("Add Student")

    if submitted:
        if not name.strip():
            st.error("Please enter the student name.")
        else:
            st.session_state.students.append({
                "Name": name.strip(),
                "Mark": mark,
                "Grade": get_grade(mark)
            })

            st.success("Student added successfully!")

# Display student results
if st.session_state.students:

    st.subheader("Student Results")
    st.table(st.session_state.students)

    # Calculate class statistics
    marks = [
        student["Mark"]
        for student in st.session_state.students
    ]

    average = sum(marks) / len(marks)

    # Display metrics
    st.subheader("Class Statistics")

    col1, col2, col3 = st.columns(3)

    col1.metric("Average", f"{average:.1f}")
    col2.metric("Highest", max(marks))
    col3.metric("Lowest", min(marks))

else:
    st.info("No students added yet.")
