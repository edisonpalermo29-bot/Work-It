import streamlit as st
from datetime import date

# App title
st.title("📚 Work It - Homework Reminder")

# Initialize session state
if "tasks" not in st.session_state:
    st.session_state.tasks = []

# --- Add Task Section ---
st.header("➕ Add Homework")

task_name = st.text_input("Task Name")
due_date = st.date_input("Due Date", min_value=date.today())
urgency = st.selectbox("Urgency", ["Low", "Medium", "High"])

if st.button("Add Task"):
    if task_name:
        st.session_state.tasks.append({
            "name": task_name,
            "date": due_date,
            "urgency": urgency
        })
        st.success("Task added!")
    else:
        st.warning("Please enter a task name")

# --- Display Tasks ---
st.header("📋 Your Tasks")

if st.session_state.tasks:
    for i, task in enumerate(st.session_state.tasks):
        st.write(f"**{task['name']}**")
        st.write(f"Due: {task['date']}")
        st.write(f"Urgency: {task['urgency']}")

        if st.button(f"Delete Task {i}"):
            st.session_state.tasks.pop(i)
            st.rerun()

        st.markdown("---")
else:
    st.info("No tasks yet. Add one above!")