import streamlit as st
import pandas as pd

st.title("Student Record Management System")

# Create empty DataFrame
if "students" not in st.session_state:
    st.session_state.students = pd.DataFrame(
        columns=["Roll No", "Name", "Course", "Marks"]
    )

# Menu
menu = st.sidebar.selectbox(
    "Select Operation",
    ["Add Student", "View Students", "Update Student", "Delete Student"]
)

# CREATE
if menu == "Add Student":

    st.header("Add Student")

    roll = st.number_input("Roll Number", min_value=1, step=1)
    name = st.text_input("Student Name")
    course = st.text_input("Course")
    marks = st.number_input("Marks", min_value=0, max_value=100)

    if st.button("Add Student"):

        if name and course:

            if roll in st.session_state.students["Roll No"].values:
                st.error("Roll Number already exists!")

            else:
                new_student = pd.DataFrame([{
                    "Roll No": roll,
                    "Name": name,
                    "Course": course,
                    "Marks": marks
                }])

                st.session_state.students = pd.concat(
                    [st.session_state.students, new_student],
                    ignore_index=True
                )

                st.success("Student Added Successfully!")

        else:
            st.warning("Please enter all details.")

# READ
elif menu == "View Students":

    st.header("All Student Records")

    if not st.session_state.students.empty:
        st.dataframe(st.session_state.students)
    else:
        st.info("No Records Found.")

# UPDATE
elif menu == "Update Student":

    st.header("Update Student")

    if not st.session_state.students.empty:

        roll = st.selectbox(
            "Select Roll Number",
            st.session_state.students["Roll No"].tolist()
        )

        index = st.session_state.students[
            st.session_state.students["Roll No"] == roll
        ].index[0]

        name = st.text_input(
            "Student Name",
            st.session_state.students.loc[index, "Name"]
        )

        course = st.text_input(
            "Course",
            st.session_state.students.loc[index, "Course"]
        )

        marks = st.number_input(
            "Marks",
            min_value=0,
            max_value=100,
            value=int(st.session_state.students.loc[index, "Marks"])
        )

        if st.button("Update Student"):

            st.session_state.students.loc[index, "Name"] = name
            st.session_state.students.loc[index, "Course"] = course
            st.session_state.students.loc[index, "Marks"] = marks

            st.success("Student Updated Successfully!")

    else:
        st.info("No Records Available.")

# DELETE
elif menu == "Delete Student":

    st.header("Delete Student")

    if not st.session_state.students.empty:

        roll = st.selectbox(
            "Select Roll Number",
            st.session_state.students["Roll No"].tolist()
        )

        if st.button("Delete Student"):

            st.session_state.students = (
                st.session_state.students[
                    st.session_state.students["Roll No"] != roll
                ].reset_index(drop=True)
            )

            st.success("Student Deleted Successfully!")

    else:
        st.info("No Records Available.")