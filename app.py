import streamlit as st
import random
from datetime import datetime, date

# -------------------------
# PAGE CONFIG
# -------------------------
st.set_page_config(
    page_title="Coding-Randomizer",
    layout="wide"
)

# -------------------------
# OPTIONAL CSS FILE
# -------------------------
try:
    with open("style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
except:
    pass

# -------------------------
# SESSION STORAGE
# -------------------------
if "users" not in st.session_state:
    st.session_state.users = {}

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "current_user" not in st.session_state:
    st.session_state.current_user = None

if "auth_mode" not in st.session_state:
    st.session_state.auth_mode = "login"

if "problem" not in st.session_state:
    st.session_state.problem = None

if "timer_start" not in st.session_state:
    st.session_state.timer_start = None

if "timer_duration" not in st.session_state:
    st.session_state.timer_duration = 0

if "shown_questions" not in st.session_state:
    st.session_state.shown_questions = {}

# -------------------------
# LOGIN / SIGNUP PAGE
# -------------------------
if not st.session_state.logged_in:

    st.title("🚀 Coding-Randomizer")
    st.caption("Practice smarter. Track streaks. Stay interview-ready.")

    st.divider()

    if st.session_state.auth_mode == "login":
        st.subheader("Login")

        login_email = st.text_input("📧 Email")
        login_password = st.text_input("🔒 Password", type="password")

        if st.button("Login", use_container_width=True):
            found_user = None

            for username, data in st.session_state.users.items():
                if (
                    data["email"] == login_email
                    and data["password"] == login_password
                ):
                    found_user = username
                    break

            if found_user:
                st.session_state.logged_in = True
                st.session_state.current_user = found_user
                st.rerun()
            else:
                st.error("Invalid email or password")

        st.write("No account yet?")

        if st.button("Create Account"):
            st.session_state.auth_mode = "signup"
            st.rerun()

    else:
        st.subheader("Create Your Account")

        signup_name = st.text_input("👤 Profile Name")
        signup_email = st.text_input("📧 Email")
        signup_password = st.text_input("🔒 Password", type="password")

        if st.button("Sign Up", use_container_width=True):
            if not signup_name or not signup_email or not signup_password:
                st.error("Fill all fields")
            elif signup_name in st.session_state.users:
                st.error("Profile already exists")
            else:
                st.session_state.users[signup_name] = {
                    "email": signup_email,
                    "password": signup_password,
                    "streak": 0,
                    "solved": 0,
                    "today": 0,
                    "last_date": None
                }

                st.success("✨ Account created successfully!")
                st.session_state.auth_mode = "login"
                st.rerun()

        if st.button("← Back to Login"):
            st.session_state.auth_mode = "login"
            st.rerun()

    st.stop()

# -------------------------
# CURRENT USER
# -------------------------
user = st.session_state.users[st.session_state.current_user]

# -------------------------
# PROBLEM DATA
# -------------------------
PROBLEMS = [
    # Original problems
    {"title": "Search in Array", "topic": "Arrays", "difficulty": "Easy", "link": "https://www.codechef.com/practice/course/arrays/ARRAYS/problems/SEARCHINARR"},
    {"title": "Discount", "topic": "Arrays", "difficulty": "Medium", "link": "https://www.codechef.com/practice/course/arrays/ARRAYS/problems/DISCOUNTT"},
    {"title": "Kitchen Cost", "topic": "Arrays", "difficulty": "Hard", "link": "https://www.codechef.com/practice/course/arrays/ARRAYS/problems/KITCHENCOST"},
    {"title": "Palindrome Check", "topic": "Strings", "difficulty": "Easy", "link": "https://www.codechef.com/practice/course/strings/STRINGS/problems/PALINDRCHECK"},
    {"title": "Title Case", "topic": "Strings", "difficulty": "Medium", "link": "https://www.codechef.com/practice/course/strings/STRINGS/problems/TITLECASE"},
    {"title": "NYRES", "topic": "Trees", "difficulty": "Easy", "link": "https://www.codechef.com/problems/NYRES"},
    {"title": "P2P", "topic": "Trees", "difficulty": "Medium", "link": "https://www.codechef.com/problems/P2P"},
    {"title": "JAG", "topic": "Graphs", "difficulty": "Easy", "link": "https://www.codechef.com/problems/JAG"},
    {"title": "MINCOLOR", "topic": "Graphs", "difficulty": "Medium", "link": "https://www.codechef.com/problems/MINCOLOR"},

    # Additional Arrays
    {"title": "Two Sum", "topic": "Arrays", "difficulty": "Easy", "link": "https://leetcode.com/problems/two-sum/"},
    {"title": "Maximum Subarray", "topic": "Arrays", "difficulty": "Medium", "link": "https://leetcode.com/problems/maximum-subarray/"},
    {"title": "Kadane's Algorithm", "topic": "Arrays", "difficulty": "Hard", "link": "https://www.geeksforgeeks.org/largest-sum-contiguous-subarray/"},

    # Additional Strings
    {"title": "Longest Substring Without Repeating", "topic": "Strings", "difficulty": "Medium", "link": "https://leetcode.com/problems/longest-substring-without-repeating-characters/"},
    {"title": "Valid Parentheses", "topic": "Strings", "difficulty": "Easy", "link": "https://leetcode.com/problems/valid-parentheses/"},
    {"title": "Roman to Integer", "topic": "Strings", "difficulty": "Easy", "link": "https://leetcode.com/problems/roman-to-integer/"},
    {"title": "Longest Palindromic Substring", "topic": "Strings", "difficulty": "Hard", "link": "https://leetcode.com/problems/longest-palindromic-substring/"},

    # Additional Trees
    {"title": "Binary Tree Level Order", "topic": "Trees", "difficulty": "Medium", "link": "https://leetcode.com/problems/binary-tree-level-order-traversal/"},
    {"title": "Maximum Depth of Binary Tree", "topic": "Trees", "difficulty": "Easy", "link": "https://leetcode.com/problems/maximum-depth-of-binary-tree/"},
    {"title": "Diameter of Binary Tree", "topic": "Trees", "difficulty": "Medium", "link": "https://leetcode.com/problems/diameter-of-binary-tree/"},

    # Additional Graphs
    {"title": "Number of Islands", "topic": "Graphs", "difficulty": "Medium", "link": "https://leetcode.com/problems/number-of-islands/"},
    {"title": "Course Schedule", "topic": "Graphs", "difficulty": "Hard", "link": "https://leetcode.com/problems/course-schedule/"},
    {"title": "Graph Valid Tree", "topic": "Graphs", "difficulty": "Medium", "link": "https://leetcode.com/problems/graph-valid-tree/"},

    # Dynamic Programming
    {"title": "Fibonacci Number", "topic": "Dynamic Programming", "difficulty": "Easy", "link": "https://leetcode.com/problems/fibonacci-number/"},
    {"title": "Climbing Stairs", "topic": "Dynamic Programming", "difficulty": "Easy", "link": "https://leetcode.com/problems/climbing-stairs/"},
    {"title": "Longest Increasing Subsequence", "topic": "Dynamic Programming", "difficulty": "Medium", "link": "https://leetcode.com/problems/longest-increasing-subsequence/"},
    {"title": "Coin Change", "topic": "Dynamic Programming", "difficulty": "Medium", "link": "https://leetcode.com/problems/coin-change/"},
    {"title": "Word Break", "topic": "Dynamic Programming", "difficulty": "Medium", "link": "https://leetcode.com/problems/word-break/"},

    # Backtracking
    {"title": "Sudoku Solver", "topic": "Backtracking", "difficulty": "Hard", "link": "https://leetcode.com/problems/sudoku-solver/"},
    {"title": "N-Queens", "topic": "Backtracking", "difficulty": "Hard", "link": "https://leetcode.com/problems/n-queens/"},
]

TOPICS = sorted(set(p["topic"] for p in PROBLEMS))

# -------------------------
# TIMER FUNCTION
# -------------------------
def get_timer(level):
    return {
        "Easy": 15 * 60,
        "Medium": 20 * 60,
        "Hard": 25 * 60
    }.get(level, 15 * 60)

# -------------------------
# SIDEBAR
# -------------------------
st.sidebar.title(f"👤 {st.session_state.current_user}")

selected_topic = st.sidebar.selectbox(
    "Select Topic",
    ["All"] + list(TOPICS)
)

selected_level = st.sidebar.selectbox(
    "Difficulty",
    ["Easy", "Medium", "Hard"]
)

if st.sidebar.button("🎲 Generate Problem"):
    topic_key = selected_topic if selected_topic != "All" else "ALL"

    if topic_key not in st.session_state.shown_questions:
        st.session_state.shown_questions[topic_key] = []

    shown = st.session_state.shown_questions[topic_key]

    filtered = [
        p for p in PROBLEMS
        if (selected_topic == "All" or p["topic"] == selected_topic)
        and p["difficulty"] == selected_level
    ]

    if not filtered:
        filtered = [
            p for p in PROBLEMS
            if selected_topic == "All" or p["topic"] == selected_topic
        ]

    available = [
        p for p in filtered
        if p["title"] not in shown
    ]

    if not available:
        st.session_state.shown_questions[topic_key] = []
        available = filtered

    if available:
        chosen = random.choice(available)
        st.session_state.shown_questions[topic_key].append(chosen["title"])
        st.session_state.problem = chosen
        st.session_state.timer_start = datetime.now()
        st.session_state.timer_duration = get_timer(selected_level)

# -------------------------
# SIDEBAR METRICS
# -------------------------
st.sidebar.metric("🔥 Streak", user["streak"])
st.sidebar.metric("✅ Solved", user["solved"])
st.sidebar.metric("📅 Today", user["today"])

# -------------------------
# MAIN PAGE
# -------------------------
st.markdown("## ⚡ Coding-Randomizer")

problem = st.session_state.problem

if problem:
    elapsed = (datetime.now() - st.session_state.timer_start).seconds
    remaining = max(st.session_state.timer_duration - elapsed, 0)

    mins = remaining // 60
    secs = remaining % 60

    st.markdown("---")
    st.subheader(f"💡 {problem['title']}")
    st.write(f"**Topic:** {problem['topic']}")
    st.write(f"**Difficulty:** {problem['difficulty']}")
    st.metric("⏱ Time Left", f"{mins:02}:{secs:02}")

    col1, col2 = st.columns(2)

    with col1:
        st.link_button("🚀 Solve Problem", problem["link"])

    with col2:
        if st.button("✅ Mark Solved"):
            user["solved"] += 1
            today = date.today()

            if user["last_date"] == today:
                user["today"] += 1
            else:
                user["today"] = 1

            if user["last_date"]:
                days = (today - user["last_date"]).days
                user["streak"] = user["streak"] + 1 if days == 1 else 1
            else:
                user["streak"] = 1

            user["last_date"] = today
            st.success("✨ Marked solved!")
