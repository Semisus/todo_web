import streamlit as st
from jinja2.sandbox import unsafe

import functions


tasks=functions.get_tasks()

def add_task():
    task=st.session_state["text_input"] + "\n"
    if task not in tasks:
        tasks.append(task)
        functions.write_tasks(tasks)
    else:
        st.warning("Task with that name already exists!",icon="⚠️")
    st.session_state["text_input"] = ""

st.title("Task Manager App")
st.subheader("Web version")
st.write("<i>Tasks:</i>",unsafe_allow_html=True)


for index, task in enumerate(tasks):
    checkbox = st.checkbox(task,key=task)
    if checkbox:
        tasks.pop(index)
        functions.write_tasks(tasks)
        del st.session_state[task]
        st.rerun()



st.text_input("Enter a task:",placeholder="Enter task here",
              on_change=add_task,key="text_input")