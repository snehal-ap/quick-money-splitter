import streamlit as st

st.title("Quick Money Splitter")

#1.Input

total_bill=st.number_input("Total Bill Amount(₹)",min_value=0.0,value=600.0)
people=st.number_input("Number of people",min_value=1,value=3,step=1)

# 2.logic and output

if st.button("Split Bill"):
    per_person=total_bill/people
    st.success(f"Each person needs to pay:₹{per_person:.2f}")
    