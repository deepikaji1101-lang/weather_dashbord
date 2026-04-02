import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from io import StringIO

# Page configuration
st.set_page_config(page_title="Student Dashboard", layout="wide")

st.title("🎓 Student Performance Dashboard")
st.write("A complete dashboard using Python, Pandas, and Streamlit (Single File Project)")

# ----------------------------------------
# Create data inside the same file (NO CSV)
# ----------------------------------------
data = """
StudentID,Name,Course,Maths,Science,English,Attendance
101,Aarav,BCA,78,82,75,92
102,Diya,BCA,85,88,90,96
103,Rohan,BCA,65,70,68,85
104,Meera,BCA,92,95,94,98
105,Arjun,BCA,72,75,70,88
106,Priya,BCA,88,90,86,94
"""

df = pd.read_csv(StringIO(data))

# ----------------------------------------
# Sidebar Filter
# ----------------------------------------
st.sidebar.header("Filters")
attendance_limit = st.sidebar.slider(
    "Minimum Attendance (%)", 0, 100, 75
)

filtered_df = df[df["Attendance"] >= attendance_limit]

# ----------------------------------------
# KPIs
# ----------------------------------------
col1, col2, col3 = st.columns(3)
col1.metric("Total Students", filtered_df.shape[0])
col2.metric("Average Attendance", f"{filtered_df['Attendance'].mean():.1f}%")
col3.metric("Average Maths Score", f"{filtered_df['Maths'].mean():.1f}")

# ----------------------------------------
# Data Table
# ----------------------------------------
st.subheader("📄 Student Data")
st.dataframe(filtered_df)

# ----------------------------------------
# Charts
# ----------------------------------------
st.subheader("📊 Subject-wise Average Scores")

avg_scores = filtered_df[["Maths", "Science", "English"]].mean()

fig1, ax1 = plt.subplots()
avg_scores.plot(kind="bar", ax=ax1)
ax1.set_ylabel("Average Marks")
ax1.set_xlabel("Subjects")
st.pyplot(fig1)

# ----------------------------------------
# Individual Student Performance
# ----------------------------------------
st.subheader("📈 Individual Student Performance")

student = st.selectbox("Select Student", filtered_df["Name"])

student_data = filtered_df[filtered_df["Name"] == student]

scores = student_data[["Maths", "Science", "English"]].iloc[0]

fig2, ax2 = plt.subplots()
scores.plot(kind="line", marker="o", ax=ax2)
ax2.set_ylim(0, 100)
ax2.set_ylabel("Marks")
ax2.set_xlabel("Subjects")
st.pyplot(fig2)

# ----------------------------------------
# Footer
# ----------------------------------------
st.markdown("---")
st.markdown("**Project By:** BCA Student | Python • Pandas • Streamlit")
