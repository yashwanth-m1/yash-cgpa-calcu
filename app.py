import streamlit as st

st.title("📊 CGPA Calculator")

# Subject credits
subjects = {
    "C": 4,
    "Maths": 3,
    "DBMS": 3,
    "Web": 3,
    "OS": 3,
    "Lab": 2
}

# Function to convert marks to grade points
def marks_to_grade_point(marks):
    if marks >= 90:
        return 10
    elif marks >= 80:
        return 9
    elif marks >= 70:
        return 8
    elif marks >= 60:
        return 7
    elif marks >= 50:
        return 6
    elif marks >= 40:
        return 5
    else:
        return 0

st.write("Enter your **marks** for each subject:")

total_points = 0
total_credits = sum(subjects.values())

for subject, credit in subjects.items():
    marks = st.number_input(f"{subject} ({credit} credits)", min_value=0, max_value=100, step=1, key=subject)
    grade_point = marks_to_grade_point(marks)
    total_points += grade_point * credit

if st.button("Calculate CGPA"):
    cgpa = total_points / total_credits
    st.success(f"🎯 Your CGPA is: **{cgpa:.2f}**")
