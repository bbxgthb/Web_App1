import streamlit as st
import functions

todos = functions.get_todos()

def add_todo():
    todo = st.session_state["new_todo"]+'\n'
    todos.append(todo)
    functions.write_todos(todos)

st.title("BuildingBlox To-Do App")
# # Warning: to view this Streamlit app on a browser, run it with
# the following command in a Terminal screen.
# # streamlit run C:\Users\Owner\PycharmProjects1\todo_app\web.py [ARGUMENTS]
st.subheader("This is a web application created in Python.")
st.write("This application is used for tracking your productivity.")

for index, todo in enumerate(todos):
    checkbox = st.checkbox(todo, key=todo)
    if checkbox:
        todos.pop(index)
        functions.write_todos(todos)
        del st.session_state[todo]
        st.rerun()

st.text_input(label="", placeholder ="Add a new to-do item...",
              on_change=add_todo, key="new_todo")
