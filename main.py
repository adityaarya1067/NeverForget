import streamlit as st
from db import (
    init_db,
    create_user,
    authenticate_user,
    add_task,
    get_user_tasks
)

REVISION_GAPS = [3, 15, 60]

def get_revision_tasks(tasks, today):
    return [
        t["task"]
        for t in tasks
        for gap in REVISION_GAPS
        if t["created_day"] + gap == today
    ]

st.set_page_config(page_title="Never Forget", layout="centered")
st.title("Never Forget – Spaced Revision System")

init_db()

if "user_id" not in st.session_state:
    st.session_state.user_id = None

if st.session_state.user_id is None:
    tab1, tab2 = st.tabs(["Login", "Sign Up"])

    with tab1:
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        if st.button("Login"):
            user_id = authenticate_user(username, password)
            if user_id:
                st.session_state.user_id = user_id
                st.success("Logged in successfully")
                st.rerun()
            else:
                st.error("Invalid credentials")

    with tab2:
        new_username = st.text_input("New Username")
        new_password = st.text_input("New Password", type="password")
        if st.button("Create Account"):
            try:
                create_user(new_username, new_password)
                st.success("Account created. Please login.")
            except:
                st.error("Username already exists")

else:
    today = st.number_input("Enter today's day number", min_value=1, step=1)

    st.subheader("Add New Learning")
    new_task = st.text_input("What did you learn today?")
    if st.button("Save Task"):
        if new_task.strip():
            add_task(st.session_state.user_id, new_task, today)
            st.success("Task saved")

    tasks = get_user_tasks(st.session_state.user_id)

    st.subheader("Tasks to Revise Today")
    revision_tasks = get_revision_tasks(tasks, today)
    if revision_tasks:
        for t in revision_tasks:
            st.write("🔁", t)
    else:
        st.write("No revisions today")

    st.subheader("Tasks Learned Today")
    today_tasks = [t["task"] for t in tasks if t["created_day"] == today]
    if today_tasks:
        for t in today_tasks:
            st.write("📘", t)
    else:
        st.write("No new learning today")

    if st.button("Logout"):
        st.session_state.user_id = None
        st.rerun()
