#drop down with grades abcdf.
#pick one, it will say you got ___
#use streamlit and deploy on streamlit cloud
import streamlit as st

st.title("My app")
grade = st.selectbox("Your grade", ["A", "B", "C", "D", "F"])
st.write("You got a " + grade + "!!!!")