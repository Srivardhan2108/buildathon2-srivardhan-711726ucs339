
# TODO 5 (extra): if the average is 75 or more, show st.success("🏆 Distinction!").
import streamlit as st

st.title("📊 Marks Table")

col1, col2, col3 = st.columns(3)
maths = col1.number_input("Maths", min_value=0, max_value=100, value=85)
physics = col2.number_input("Physics", min_value=0, max_value=100, value=78)
chemistry = col3.number_input("Chemistry", min_value=0, max_value=100, value=90)

average = (maths + physics + chemistry) / 3
st.metric("Average", f"{average:.1f}")

data = {
    "Subject": ["Maths", "Physics", "Chemistry"],
    "Marks": [maths, physics, chemistry],
}
st.bar_chart(data, x="Subject", y="Marks")