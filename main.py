
import json
import uuid
from datetime import date, datetime, time
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="LifeSync | Your Life, Your Balance",
    page_icon="❤️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# DATABASE
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "database"
DATA_DIR.mkdir(exist_ok=True)

FILES = {
    "tasks": DATA_DIR / "tasks.json",
    "reminders": DATA_DIR / "reminders.json",
    "habits": DATA_DIR / "habits.json",
    "expenses": DATA_DIR / "expenses.json",
    "notes": DATA_DIR / "notes.json",
    "goals": DATA_DIR / "goals.json"
}


def load_data(section):
    path = FILES[section]

    if not path.exists():
        path.write_text("[]", encoding="utf-8")

    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []


def save_data(section, data):
    FILES[section].write_text(
        json.dumps(data, indent=4, ensure_ascii=False),
        encoding="utf-8"
    )


def new_id():
    return str(uuid.uuid4())


def money(value):
    return f"₹{float(value):,.2f}"


# SESSION STATE
if "theme" not in st.session_state:
    st.session_state.theme = "Dark"

if "page" not in st.session_state:
    st.session_state.page = "Dashboard"


# THEME COLORS
dark = st.session_state.theme == "Dark"

if dark:
    bg = "#35101F"
    sidebar_bg = "#481326"
    card = "#5B192E"
    text = "#FFF0F3"
    muted = "#E7B7C5"
    accent = "#FF304F"
    border = "#87364D"
else:
    bg = "#5A1930"
    sidebar_bg = "#70213D"
    card = "#85304C"
    text = "#FFF0F3"
    muted = "#F2C5D1"
    accent = "#FF7892"
    border = "#A94A66"


# CUSTOM CSS
st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    html, body, [data-testid="stAppViewContainer"] {{
        background: {bg};
        color: {text};
        font-family: 'Inter', sans-serif;
    }}

    [data-testid="stHeader"] {{
        background: transparent;
    }}

    [data-testid="stSidebar"] {{
        background: {sidebar_bg};
    }}

    [data-testid="stMarkdownContainer"],
    p, label, h1, h2, h3, h4 {{
        color: {text};
    }}

    [data-testid="stMetric"] {{
        background: {card};
        border: 1px solid {border};
        padding: 18px;
        border-radius: 16px;
    }}

    div.stButton > button,
    div.stDownloadButton > button {{
        background: linear-gradient(120deg, {accent}, #A9002D);
        color: #FFF0F3;
        border: 0;
        border-radius: 10px;
        font-weight: 700;
        min-height: 42px;
    }}

    div.stButton > button:hover {{
        border: 1px solid #FFD0DA;
        filter: brightness(1.08);
    }}

    input, textarea, [data-baseweb="select"] > div {{
        background-color: {card} !important;
        color: {text} !important;
        border-color: {border} !important;
    }}

    [data-testid="stProgressBar"] > div > div {{
        background: linear-gradient(90deg, {accent}, #F18AA3);
    }}

    hr {{
        border-color: {border};
    }}

    

/* PROFESSIONAL CUSTOM CURSOR */

* {{
    cursor: crosshair;
    caret-color: #FF5575;
}}

button,
a,
input,
textarea,
select,
[role="button"],
.stButton > button {{
    cursor: pointer !important;
}}

button:hover,
a:hover {{
    filter: brightness(1.08);
}}



    ::-webkit-scrollbar {{
        width: 8px;
    }}

    ::-webkit-scrollbar-thumb {{
        background: linear-gradient({accent}, #A9002D);
        border-radius: 10px;
    }}

    .hero {{
        background: linear-gradient(120deg, #861B36, #C52B50, #F18AA3);
        padding: 30px;
        border-radius: 20px;
        margin-bottom: 20px;
    }}

    .hero h1, .hero p {{
        color: #FFF0F3 !important;
    }}
    </style>
    """,
    unsafe_allow_html=True
)


# SIDEBAR
PAGES = [
    "Dashboard",
    "Daily Planner",
    "Smart Reminders",
    "Personal Care",
    "Expense Manager",
    "Notes & Journal",
    "Goal Tracker",
    "Analytics"
]

with st.sidebar:
    st.markdown(
        f"<h1 style='color:{accent};'>❤️ LifeSync</h1>",
        unsafe_allow_html=True
    )

    st.caption("YOUR LIFE. YOUR BALANCE.")
    st.divider()

    st.markdown("### ⚙️ Appearance")

    st.session_state.theme = st.radio(
        "Choose Theme",
        ["Dark", "Light"],
        index=0 if st.session_state.theme == "Dark" else 1,
        horizontal=True
    )

    st.divider()
    st.markdown("### MENU")

    selected = st.radio(
        "Navigation",
        PAGES,
        index=PAGES.index(st.session_state.page),
        label_visibility="collapsed"
    )

    st.session_state.page = selected

    st.divider()
    st.markdown("### ❤️ Stay Balanced")
    st.caption("Plan • Focus • Achieve")


page = st.session_state.page


# LOAD DATABASE
tasks = load_data("tasks")
reminders = load_data("reminders")
habits = load_data("habits")
expenses = load_data("expenses")
notes = load_data("notes")
goals = load_data("goals")


# DASHBOARD
if page == "Dashboard":

    st.markdown(
        """
        <div class="hero">
            <h1>Welcome to LifeSync ✨</h1>
            <p>Your life. Your goals. Your perfect balance.</p>
            <p>One beautiful space to organize everything that matters.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    today = date.today().isoformat()

    today_tasks = [
        x for x in tasks if x.get("date") == today
    ]

    completed_today = [
        x for x in today_tasks if x.get("completed")
    ]

    pending_reminders = [
        x for x in reminders if not x.get("completed")
    ]

    active_goals = [
        x for x in goals if not x.get("completed")
    ]

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Today's Tasks", len(today_tasks))
    c2.metric("Completed", len(completed_today))
    c3.metric("Reminders", len(pending_reminders))
    c4.metric("Active Goals", len(active_goals))

    st.subheader("Your Overview")

    progress = (
        len(completed_today) / len(today_tasks)
        if today_tasks else 0
    )

    st.write("Today's Task Progress")
    st.progress(progress)
    st.caption(f"{int(progress * 100)}% completed")

    left, right = st.columns(2)

    with left:
        st.markdown("#### 📅 Today's Focus")

        if today_tasks:
            for item in today_tasks[:6]:
                mark = "✅" if item.get("completed") else "◻️"
                st.write(f"{mark} **{item.get('title', '')}**")
        else:
            st.info("No tasks planned for today.")

    with right:
        st.markdown("#### ⏰ Upcoming Reminders")

        if pending_reminders:
            for item in pending_reminders[:6]:
                st.write(
                    f"🔔 **{item.get('title', '')}** — "
                    f"{item.get('date', '')} {item.get('time', '')}"
                )
        else:
            st.info("No pending reminders.")

    total_expense = sum(
        float(x.get("amount", 0))
        for x in expenses
        if x.get("kind") == "Expense"
    )

    st.markdown("#### 💰 Expense Snapshot")
    st.metric("Total Recorded Expenses", money(total_expense))

# =========================================================
# DAILY PLANNER
# =========================================================

elif page == "Daily Planner":

    st.title("📅 Daily Planner")
    st.write("Plan your day, track tasks, and stay focused.")

    with st.expander("➕ Add a New Task", expanded=True):

        with st.form("add_task", clear_on_submit=True):

            title = st.text_input("Task Title")
            description = st.text_area("Description")
            task_date = st.date_input("Date", value=date.today())

            priority = st.selectbox(
                "Priority",
                ["Low", "Medium", "High"]
            )

            submitted = st.form_submit_button("Add Task")

            if submitted:

                if title.strip():

                    tasks.append({
                        "id": new_id(),
                        "title": title.strip(),
                        "description": description.strip(),
                        "date": task_date.isoformat(),
                        "priority": priority,
                        "completed": False
                    })

                    save_data("tasks", tasks)

                    st.success("Task added successfully!")
                    st.rerun()

                else:
                    st.warning("Please enter a task title.")

    search = st.text_input("🔎 Search Tasks")

    filter_status = st.selectbox(
        "Show Tasks",
        ["All", "Pending", "Completed"]
    )

    visible = [
        x for x in tasks
        if search.lower() in x.get("title", "").lower()
        and (
            filter_status == "All"
            or (
                filter_status == "Completed"
                and x.get("completed")
            )
            or (
                filter_status == "Pending"
                and not x.get("completed")
            )
        )
    ]

    if not visible:
        st.info("No tasks found.")

    for item in visible:

        with st.container(border=True):

            col1, col2, col3 = st.columns([5, 1, 1])

            with col1:

                mark = "✅" if item.get("completed") else "◻️"

                st.markdown(
                    f"**{mark} {item.get('title', '')}**"
                )

                st.caption(
                    f"{item.get('date', '')} · "
                    f"{item.get('priority', '')} Priority"
                )

                if item.get("description"):
                    st.write(item["description"])

            with col2:

                if st.button(
                    "Undo" if item.get("completed") else "Done",
                    key=f"task_done_{item['id']}"
                ):

                    item["completed"] = not item.get(
                        "completed", False
                    )

                    save_data("tasks", tasks)
                    st.rerun()

            with col3:

                if st.button(
                    "Delete",
                    key=f"task_del_{item['id']}"
                ):

                    tasks = [
                        x for x in tasks
                        if x.get("id") != item["id"]
                    ]

                    save_data("tasks", tasks)
                    st.rerun()


# =========================================================
# SMART REMINDERS
# =========================================================

elif page == "Smart Reminders":

    st.title("⏰ Smart Reminders")
    st.write("Keep important moments from slipping away.")

    with st.form("add_reminder", clear_on_submit=True):

        title = st.text_input("Reminder Title")
        description = st.text_area("Details")

        reminder_date = st.date_input(
            "Reminder Date",
            value=date.today()
        )

        reminder_time = st.time_input(
            "Reminder Time",
            value=time(9, 0)
        )

        category = st.selectbox(
            "Category",
            ["Study", "Personal", "College", "Work", "Other"]
        )

        submitted = st.form_submit_button("Save Reminder")

        if submitted:

            if title.strip():

                reminders.append({
                    "id": new_id(),
                    "title": title.strip(),
                    "description": description.strip(),
                    "date": reminder_date.isoformat(),
                    "time": reminder_time.strftime("%H:%M"),
                    "category": category,
                    "completed": False
                })

                save_data("reminders", reminders)

                st.success("Reminder saved!")
                st.rerun()

            else:
                st.warning("Enter a reminder title.")

    st.subheader("Your Reminders")

    sorted_reminders = sorted(
        reminders,
        key=lambda x: (
            x.get("date", ""),
            x.get("time", "")
        )
    )

    if not sorted_reminders:
        st.info("No reminders created yet.")

    for item in sorted_reminders:

        with st.container(border=True):

            a, b, c = st.columns([5, 1, 1])

            with a:

                st.markdown(
                    f"**🔔 {item.get('title', '')}**"
                )

                st.caption(
                    f"{item.get('date', '')} at "
                    f"{item.get('time', '')} · "
                    f"{item.get('category', '')}"
                )

                if item.get("description"):
                    st.write(item["description"])

                if item.get("completed"):
                    st.success("Completed")

            with b:

                if st.button(
                    "Undo" if item.get("completed") else "Done",
                    key=f"rem_done_{item['id']}"
                ):

                    item["completed"] = not item.get(
                        "completed", False
                    )

                    save_data("reminders", reminders)
                    st.rerun()

            with c:

                if st.button(
                    "Delete",
                    key=f"rem_del_{item['id']}"
                ):

                    reminders = [
                        x for x in reminders
                        if x.get("id") != item["id"]
                    ]

                    save_data("reminders", reminders)
                    st.rerun()


# =========================================================
# PERSONAL CARE
# =========================================================

elif page == "Personal Care":

    st.title("🌸 Personal Care")
    st.write("Build simple routines and track your daily habits.")

    with st.form("add_habit", clear_on_submit=True):

        habit_name = st.text_input(
            "Habit Name",
            placeholder="Example: Read for 20 minutes"
        )

        habit_category = st.selectbox(
            "Category",
            [
                "Study",
                "Wellness",
                "Productivity",
                "Personal",
                "Other"
            ]
        )

        submitted = st.form_submit_button("Add Habit")

        if submitted:

            if habit_name.strip():

                habits.append({
                    "id": new_id(),
                    "name": habit_name.strip(),
                    "category": habit_category,
                    "done_dates": []
                })

                save_data("habits", habits)

                st.success("Habit added!")
                st.rerun()

            else:
                st.warning("Enter a habit name.")

    st.subheader("Daily Habits")

    today = date.today().isoformat()

    if not habits:
        st.info("Add your first habit to get started.")

    for habit in habits:

        with st.container(border=True):

            done = today in habit.get("done_dates", [])

            a, b, c = st.columns([5, 1, 1])

            with a:

                st.markdown(
                    f"**🌷 {habit.get('name', '')}**"
                )

                st.caption(
                    habit.get("category", "Personal")
                )

                st.caption(
                    f"Completed {len(habit.get('done_dates', []))} day(s)"
                )

            with b:

                if st.button(
                    "Completed" if done else "Mark Done",
                    key=f"habit_{habit['id']}",
                    disabled=done
                ):

                    habit.setdefault(
                        "done_dates", []
                    ).append(today)

                    save_data("habits", habits)
                    st.rerun()

            with c:

                if st.button(
                    "Delete",
                    key=f"habit_del_{habit['id']}"
                ):

                    habits = [
                        x for x in habits
                        if x.get("id") != habit["id"]
                    ]

                    save_data("habits", habits)
                    st.rerun()


# =========================================================
# EXPENSE MANAGER
# =========================================================

elif page == "Expense Manager":

    st.title("💰 Expense Manager")
    st.write("Track your income and expenses in one place.")

    with st.form("add_transaction", clear_on_submit=True):

        title = st.text_input("Transaction Name")

        amount = st.number_input(
            "Amount (₹)",
            min_value=0.0,
            step=10.0
        )

        kind = st.selectbox(
            "Transaction Type",
            ["Expense", "Income"]
        )

        category = st.selectbox(
            "Category",
            [
                "Food",
                "Travel",
                "Education",
                "Shopping",
                "Bills",
                "Salary",
                "Other"
            ]
        )

        trans_date = st.date_input(
            "Transaction Date",
            value=date.today()
        )

        submitted = st.form_submit_button("Add Transaction")

        if submitted:

            if title.strip() and amount > 0:

                expenses.append({
                    "id": new_id(),
                    "title": title.strip(),
                    "amount": float(amount),
                    "kind": kind,
                    "category": category,
                    "date": trans_date.isoformat()
                })

                save_data("expenses", expenses)

                st.success("Transaction saved!")
                st.rerun()

            else:
                st.warning(
                    "Enter a name and an amount greater than zero."
                )

    # CALCULATIONS

    income_total = sum(
        float(x.get("amount", 0))
        for x in expenses
        if x.get("kind") == "Income"
    )

    expense_total = sum(
        float(x.get("amount", 0))
        for x in expenses
        if x.get("kind") == "Expense"
    )

    balance = income_total - expense_total

    m1, m2, m3 = st.columns(3)

    m1.metric("Total Income", money(income_total))
    m2.metric("Total Expenses", money(expense_total))
    m3.metric("Balance", money(balance))

    # TRANSACTION HISTORY

    st.subheader("Transaction History")

    if expenses:

        df = pd.DataFrame(expenses)

        st.dataframe(
            df[
                [
                    "date",
                    "title",
                    "kind",
                    "category",
                    "amount"
                ]
            ],
            use_container_width=True,
            hide_index=True
        )

        # EXPENSE CHART

        expense_df = df[
            df["kind"] == "Expense"
        ]

        if not expense_df.empty:

            st.subheader("Expenses by Category")

            grouped = expense_df.groupby(
                "category",
                as_index=False
            )["amount"].sum()

            fig = px.pie(
                grouped,
                names="category",
                values="amount",
                hole=0.48
            )

            fig.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font_color=text
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        if st.button("Clear All Transactions"):

            save_data("expenses", [])
            st.rerun()

    else:
        st.info("No transactions yet. Add your first transaction above.")

# =========================================================
# NOTES & JOURNAL
# =========================================================

elif page == "Notes & Journal":

    st.title("📝 Notes & Journal")
    st.write("Save your thoughts, ideas, class notes and reflections.")

    with st.form("add_note", clear_on_submit=True):

        title = st.text_input("Note Title")

        content = st.text_area(
            "Write Your Note",
            height=160
        )

        submitted = st.form_submit_button("Save Note")

        if submitted:

            if title.strip() or content.strip():

                notes.append({
                    "id": new_id(),
                    "title": title.strip() or "Untitled",
                    "content": content.strip(),
                    "created": datetime.now().strftime(
                        "%Y-%m-%d %H:%M"
                    )
                })

                save_data("notes", notes)

                st.success("Note saved successfully!")
                st.rerun()

            else:
                st.warning("Write something before saving.")

    st.divider()

    search_note = st.text_input("🔎 Search Notes")

    matched = [
        x for x in notes
        if search_note.lower() in (
            x.get("title", "") + " " +
            x.get("content", "")
        ).lower()
    ]

    if not matched:
        st.info("No matching notes found.")

    for note in reversed(matched):

        with st.expander(
            f"🗒️ {note.get('title', 'Untitled')} · "
            f"{note.get('created', '')}"
        ):

            st.write(note.get("content", ""))

            if st.button(
                "Delete Note",
                key=f"note_del_{note['id']}"
            ):

                notes = [
                    x for x in notes
                    if x.get("id") != note["id"]
                ]

                save_data("notes", notes)
                st.rerun()


# =========================================================
# GOAL TRACKER
# =========================================================

elif page == "Goal Tracker":

    st.title("🎯 Goal Tracker")
    st.write("Turn big plans into small, trackable steps.")

    with st.form("add_goal", clear_on_submit=True):

        goal_name = st.text_input("Goal Name")

        description = st.text_area(
            "Goal Description"
        )

        target_date = st.date_input(
            "Target Date",
            value=date.today()
        )

        submitted = st.form_submit_button("Create Goal")

        if submitted:

            if goal_name.strip():

                goals.append({
                    "id": new_id(),
                    "name": goal_name.strip(),
                    "description": description.strip(),
                    "target": target_date.isoformat(),
                    "progress": 0,
                    "completed": False
                })

                save_data("goals", goals)

                st.success("Goal created successfully!")
                st.rerun()

            else:
                st.warning("Enter a goal name.")

    st.divider()
    st.subheader("Your Goals")

    if not goals:
        st.info("No goals created yet.")

    for goal in goals:

        with st.container(border=True):

            st.markdown(
                f"**🎯 {goal.get('name', '')}**"
            )

            st.caption(
                f"Target Date: {goal.get('target', '')}"
            )

            if goal.get("description"):
                st.write(goal["description"])

            current = int(goal.get("progress", 0))

            new_progress = st.slider(
                "Goal Progress",
                min_value=0,
                max_value=100,
                value=current,
                step=5,
                key=f"goal_progress_{goal['id']}",
                disabled=goal.get("completed", False)
            )

            if new_progress != current:

                goal["progress"] = new_progress
                goal["completed"] = new_progress == 100

                save_data("goals", goals)
                st.rerun()

            st.progress(
                int(goal.get("progress", 0)) / 100
            )

            st.caption(
                f"{goal.get('progress', 0)}% completed"
            )

            a, b = st.columns(2)

            with a:

                if st.button(
                    "Mark Complete",
                    key=f"goal_done_{goal['id']}"
                ):

                    goal["progress"] = 100
                    goal["completed"] = True

                    save_data("goals", goals)
                    st.rerun()

            with b:

                if st.button(
                    "Delete Goal",
                    key=f"goal_del_{goal['id']}"
                ):

                    goals = [
                        x for x in goals
                        if x.get("id") != goal["id"]
                    ]

                    save_data("goals", goals)
                    st.rerun()


# =========================================================
# ANALYTICS
# =========================================================

elif page == "Analytics":

    st.title("📊 Analytics")
    st.write("A simple overview of your activity and progress.")

    total_tasks = len(tasks)

    done_tasks = sum(
        1 for x in tasks
        if x.get("completed")
    )

    pending_tasks = total_tasks - done_tasks

    total_goals = len(goals)

    completed_goals = sum(
        1 for x in goals
        if x.get("completed")
    )

    total_habits = len(habits)
    total_notes = len(notes)

    # OVERVIEW METRICS

    a, b, c, d = st.columns(4)

    a.metric("Total Tasks", total_tasks)
    b.metric("Tasks Completed", done_tasks)
    c.metric("Goals Completed", completed_goals)
    d.metric("Notes Saved", total_notes)

    st.divider()

    # TASK ANALYTICS

    st.subheader("📅 Task Summary")

    if total_tasks:

        task_df = pd.DataFrame({
            "Status": ["Completed", "Pending"],
            "Count": [done_tasks, pending_tasks]
        })

        fig = px.bar(
            task_df,
            x="Status",
            y="Count",
            color="Status",
            text="Count"
        )

        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color=text,
            showlegend=False
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    else:
        st.info("Add tasks to view task analytics.")

    st.divider()

    # GOAL ANALYTICS

    st.subheader("🎯 Goal Progress")

    if goals:

        goal_df = pd.DataFrame([
            {
                "Goal": x.get("name", "Goal"),
                "Progress": int(x.get("progress", 0))
            }
            for x in goals
        ])

        fig2 = px.bar(
            goal_df,
            x="Goal",
            y="Progress",
            range_y=[0, 100],
            text="Progress"
        )

        fig2.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color=text
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )

    else:
        st.info("Create goals to view goal analytics.")

    st.divider()

    # ACTIVITY SUMMARY

    st.subheader("❤️ Your Activity")

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Habits Created",
            total_habits
        )

        st.metric(
            "Reminders Created",
            len(reminders)
        )

    with col2:

        st.metric(
            "Notes Saved",
            total_notes
        )

        st.metric(
            "Tasks Completed",
            f"{done_tasks} / {total_tasks}"
        )


# =========================================================
# FOOTER
# =========================================================

st.markdown("---")

st.markdown(
    """
    <div style="text-align:center; padding:15px;">
        <p>❤️ LifeSync</p>
        <p>Your Life. Your Goals. Your Perfect Balance.</p>
        <p>Organize your day • Focus on your goals • Grow every day</p>
    </div>
    """,
    unsafe_allow_html=True
)
