import streamlit as st
import sqlite3
from datetime import date

# ---------- DB SETUP ----------
conn = sqlite3.connect("journal.db", check_same_thread=False)
c = conn.cursor()

c.execute("""
CREATE TABLE IF NOT EXISTS journal (
    entry_date TEXT PRIMARY KEY,
    content TEXT
)
""")
conn.commit()

# ---------- UI ----------
st.title("📅 Daily Journal")

selected_date = st.date_input(
    "Select a date",
    date.today()
)

# ---------- LOAD EXISTING ENTRY ----------
c.execute(
    "SELECT content FROM journal WHERE entry_date = ?",
    (str(selected_date),)
)
result = c.fetchone()

text = result[0] if result else ""

entry = st.text_area(
    f"📝 What did you do on {selected_date}?",
    value=text,
    height=250
)

# ---------- SAVE ----------
if st.button("💾 Save Entry"):
    c.execute(
        "INSERT OR REPLACE INTO journal VALUES (?, ?)",
        (str(selected_date), entry)
    )
    conn.commit()
    st.success("Entry saved successfully ✅")
