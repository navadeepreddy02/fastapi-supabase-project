import streamlit as st
import requests


def login():
    st.subheader("login")
    name = st.text_input("name")
    email=st.text_input("email",key="login_email")
    password=st.text_input("password",key="login_password")
    roles=st.text_input("role",key="login_role")

    login_btn = st.button("Login")

    if login_btn:
        payload={
            "name":name,
            "email":email,
            "password":password,
            "role":roles
        }



        res=requests.post("http://127.0.0.1:8000/login",
        json=payload)
        if res.status_code==200:
            st.write(res.json())
            st.session_state["user_loggedin"]=res.json()
            st.divider()

            st.write(st.session_state["user_loggedin"]["loggedin_user_email"]["data"][0]["email"])
            st.rerun()
        else:
            st.write("login failed")