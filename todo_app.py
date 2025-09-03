import streamlit as st
import pandas as pd
import altair as alt

st.title("📊 Data-Driven To-Do List App")

# Load tasks from session state
if 'tasks' not in st.session_state:
    st.session_state.tasks = pd.DataFrame(columns=["Task", "Category", "Priority", "Completed"])

# Add a new task
with st.form("Add Task"):
    task = st.text_input("Task name")
    category = st.selectbox("Category", ["Work", "Personal", "Study"])
    priority = st.selectbox("Priority", ["High", "Medium", "Low"])
    submitted = st.form_submit_button("Add Task")
    if submitted and task:
        st.session_state.tasks = pd.concat([
            st.session_state.tasks,
            pd.DataFrame([[task, category, priority, False]], columns=st.session_state.tasks.columns)
        ], ignore_index=True)

# Display tasks with checkboxes
st.subheader("Your Tasks")
for i, row in st.session_state.tasks.iterrows():
    completed = st.checkbox(f"{row['Task']} ({row['Category']}, {row['Priority']})", value=row['Completed'], key=i)
    st.session_state.tasks.at[i, 'Completed'] = completed

# Analytics Section
st.subheader("📈 Task Analytics")
if not st.session_state.tasks.empty:
    # Tasks per category
    cat_chart = alt.Chart(st.session_state.tasks).mark_bar().encode(
        x='Category', y='count()', color='Category'
    )
    st.altair_chart(cat_chart, use_container_width=True)

    # Tasks by priority
    prio_chart = alt.Chart(st.session_state.tasks).mark_bar().encode(
        x='Priority', y='count()', color='Priority'
    )
    st.altair_chart(prio_chart, use_container_width=True)

    # Completed vs Pending
    status_chart = alt.Chart(st.session_state.tasks).mark_bar().encode(
        x='Completed', y='count()', color='Completed'
    )
    st.altair_chart(status_chart, use_container_width=True)
