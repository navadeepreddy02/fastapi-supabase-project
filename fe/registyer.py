import streamlit as st
import requests


def register():
    st.subheader("register")
    name=st.text_input("Name")
    email=st.text_input("email")
    password=st.text_input("password",type="password")
    role = st.selectbox(
    "role",
    [
        "recruiter",
        "job_seeker"
    ]
)


    reg_btn=st.button("Register")

    if reg_btn:
        payload={
            "name":name,
            "email":email,
            "password":password,
            "role":role
        }

        res=requests.post("http://127.0.0.1:8000/register",json = payload)

        if res.status_code==200:
            st.write(res.json())
        else:
            st.write("some error")

