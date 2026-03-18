import streamlit as st
from datetime import date


st.set_page_config(page_title="Mobile Task App", layout="centered")

st.title("📱 Mobile Task Manager")


if "tasks" not in st.session_state:
    st.session_state.tasks = []


st.subheader("Your Tasks")

if len(st.session_state.tasks) == 0:
    st.write("No tasks yet.")

for i, task in enumerate(st.session_state.tasks):
    col1, col2, col3 = st.columns([5,2,1])

    with col1:
        st.write(f"{task['name']}")

    with col2:
        st.write(task["date"])

    with col3:
        if st.checkbox("✔", key=i):
            st.session_state.tasks.pop(i)
            st.rerun()


st.divider()
st.subheader("Task Creation")

task_name = st.text_input("Task Name")

task_date = st.date_input("Date Due", value=date.today())

urgency = st.radio(
    "Task Urgency",
    ["❗ High", "⚠ Medium", "⬜ Low"],
    horizontal=True
)


if st.button("CREATE TASK"):
    if task_name != "":
        st.session_state.tasks.append({
            "name": task_name,
            "date": task_date,
            "urgency": urgency
        })
        st.success("Task Created!")
        st.rerun()
    else:
        st.warning("Enter a task name")