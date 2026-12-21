import streamlit as st

st.title("O-Level to IBCC Equivalence Calculator")
st.write("Convert your 8 O-Level grades into Pakistani IBCC marks (out of 1200).")
st.caption("Disclaimer: This is an unofficial student estimation tool and is not affiliated with IBCC.")

grades_list = ["A*", "A", "B", "C", "D", "E"]
total_marks = 0

grade = st.selectbox("English :", grades_list)
if grade == "A*":
    marks = 90
elif grade == "A":
    marks = 85
elif grade == "B":
    marks = 75
elif grade == "C":
    marks = 65
elif grade == "D":
    marks = 55
elif grade == "E":
    marks = 45
else:
    marks = 0
total_marks += marks

grade = st.selectbox("Maths :", grades_list)
if grade == "A*":
    marks = 90
elif grade == "A":
    marks = 85
elif grade == "B":
    marks = 75
elif grade == "C":
    marks = 65
elif grade == "D":
    marks = 55
elif grade == "E":
    marks = 45
else:
    marks = 0
total_marks += marks

grade = st.selectbox("Physics :", grades_list)
if grade == "A*":
    marks = 90
elif grade == "A":
    marks = 85
elif grade == "B":
    marks = 75
elif grade == "C":
    marks = 65
elif grade == "D":
    marks = 55
elif grade == "E":
    marks = 45
else:
    marks = 0
total_marks += marks

grade = st.selectbox("Chemistry :", grades_list)
if grade == "A*":
    marks = 90
elif grade == "A":
    marks = 85
elif grade == "B":
    marks = 75
elif grade == "C":
    marks = 65
elif grade == "D":
    marks = 55
elif grade == "E":
    marks = 45
else:
    marks = 0
total_marks += marks

grade = st.selectbox("Computer :", grades_list)
if grade == "A*":
    marks = 90
elif grade == "A":
    marks = 85
elif grade == "B":
    marks = 75
elif grade == "C":
    marks = 65
elif grade == "D":
    marks = 55
elif grade == "E":
    marks = 45
else:
    marks = 0
total_marks += marks

grade = st.selectbox("Islamiyat :", grades_list)
if grade == "A*":
    marks = 90
elif grade == "A":
    marks = 85
elif grade == "B":
    marks = 75
elif grade == "C":
    marks = 65
elif grade == "D":
    marks = 55
elif grade == "E":
    marks = 45
else:
    marks = 0
total_marks += marks

grade = st.selectbox("Pakistan Studies :", grades_list)
if grade == "A*":
    marks = 90
elif grade == "A":
    marks = 85
elif grade == "B":
    marks = 75
elif grade == "C":
    marks = 65
elif grade == "D":
    marks = 55
elif grade == "E":
    marks = 45
else:
    marks = 0
total_marks += marks

grade = st.selectbox("Urdu :", grades_list)
if grade == "A*":
    marks = 90
elif grade == "A":
    marks = 85
elif grade == "B":
    marks = 75
elif grade == "C":
    marks = 65
elif grade == "D":
    marks = 55
elif grade == "E":
    marks = 45
else:
    marks = 0
total_marks += marks

if st.button("Calculate Equivalence"):
    scaled_score = round((total_marks / 800) * 1200, 2)
    percentage = round((total_marks / 800) * 100, 2)
    st.success(f"You scored {scaled_score} out of 1200 ({percentage}%)")
