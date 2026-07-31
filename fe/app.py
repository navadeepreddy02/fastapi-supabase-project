#pip install streamlit

import streamlit as st
from registyer import register
from login import login

st.title("FastApi + Supabse Backend Architecture")

tab1,tab2=st.tabs(["Register","Login"])

with tab1:
    register()

with tab2:
    if "user_loggedin" not in st.session_state:
        login()
    else:
        if st.session_state["user_loggedin"]["loggedin_user_email"]["data"]["role"]=="recruiter":
            st.switch_page("pages/recruiter.py")
        elif st.session_state["user_loggedin"]["loggedin_user_email"]["data"]["role"]=="job_seeker":
            st.switch_page("pages/job_seeker.py")
