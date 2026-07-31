import streamlit as st
import requests

st.title("job dashboard")

if st.session_state["user_loggedin"]["loggedin_user_email"]["data"]["role"] != "job_seeker":
    st.error("you will be not able to access this role due to different role")
    st.switch_page("app.py")


st.button("get_all_jobs")

fetch_all_r_jobs=st.button("get_all_jobs")

if fetch_all_r_jobs:
    res=requests.get("http://127.0.0.1:8000/get_all_r_jobs")
    if res.status_code == 200:
        st.write(res.json())
    else:
        st.write("something wrong")

if st.button("Logout"):
    st.session_state.clear()
    st.switch_page("app.py")