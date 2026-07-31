import streamlit as st
import requests

st.title("recruiter dashboard")

logged_in_user_id = st.session_state["user_loggedin"]["loggedin_user_email"]["data"][0]["id"]
if st.session_state["user_loggedin"]["loggedin_user_email"]["data"][0]["role"] != "recuriter":
    st.error("you will be not able to access this role due to different role")
    st.switch_page("app.py")

st.header("post job")

title = st.text_input("Job Title")
company = st.text_input("Company Name")
location = st.text_input("Location")
salary = st.text_input("Salary")
description = st.text_area("Job Description")

postJob=st.button("postJob")
get_jobs=st.button("getJobs")

if get_jobs:
    payload={
        "recruiter_id": logged_in_user_id
    }
    res=requests.get("http://127.0.0.1:8000/get_jobs",json=payload)
    if res.status_code==200:
        st.success("got all jobs")
        st.write(res.json())
        


if postJob:
    
    payload = {
        "recruiter_id": logged_in_user_id,
        "title": title,
        "company": company,
        "location": location,
        "salary": salary,
        "description": description
    }

    res=requests.post("http://127.0.0.1:8000/post_job",json=payload)

    if res.status_code == 200:
        st.write("job posted successfully...")
    else:
        st.write("job not posted something went wrong")

if st.button("Logout"):
    st.session_state.clear()
    st.switch_page("app.py")
