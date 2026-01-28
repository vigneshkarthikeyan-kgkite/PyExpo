import streamlit as st
import pandas as pd 

st.set_page_config(page_title="Student Manaement System",layout="centered")

if 'students' not in st.session_state:
    st.session_state.students = []
if 'next_id' not in st.session_state:
    st.session_state.next_id=1

st.title(" STUDENT MANAGEMENT SYSTEM ")
st.markdown(" WELCOME TO STUDENT DATA ")

st.sidebar.title(" OPERATION ")

name=st.text_input("Enter Student Name")
next_id=st.number_input("Enter Student ID",min_value=1,value=st.session_state.next_id,step=1)

if st.button("ADD STUDENT"):
    if name:
        st.session_state.students.append({
            "name":name,
            "student_id":round(next_id)
            })
    else:
        st.error("Enter Valid Details")
if st.button("VIEW STUDENTS"):
    if st.session_state.students:
        df=pd.DataFrame(st.session_state.students)
        st.table(df)
    else:
        st.info("No Students Available")   
if st.button("CLEAR STUDENTS"):
    st.session_state.students.clear()
    st.success("All Student Records Cleared")