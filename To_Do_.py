import streamlit as st

# Page config
st.set_page_config(page_title="To-Do App", page_icon="📝", layout="centered")

# Title
st.title("📝 To-Do Application")
st.write("Organize your tasks efficiently")

# Initialize session state
if "tasks" not in st.session_state:
    st.session_state.tasks = []

# Input section
with st.container():
    task = st.text_input("Add a new task", placeholder="Enter your task here...")

    if st.button("➕ Add Task"):
        if task.strip():
            st.session_state.tasks.append(task.strip())
            st.success("Task added successfully!")
        else:
            st.warning("Please enter a valid task.")

st.divider()

# Task list section
st.subheader("📌 Your Tasks")

if not st.session_state.tasks:
    st.info("No tasks added yet.")
else:
    for index, task in enumerate(st.session_state.tasks):
        col1, col2 = st.columns([6, 1])

        with col1:
            st.write(f"**{index + 1}.** {task}")

        with col2:
            if st.button("🗑️", key=f"delete_{index}"):
                st.session_state.tasks.pop(index)
                st.success("Task deleted!")
                st.rerun()
