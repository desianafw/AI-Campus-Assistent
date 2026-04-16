# 1. IMPORT
# 2. LOAD DATA / DATABASE
# 3. FUNCTION (get_answer, SQL, AI, dll)
# 4. UI
# 5. MAIN LOGIC

import streamlit as st
import pandas as pd
import random
import sqlite3

# ===== LOAD DATA =====
conn = sqlite3.connect("campus.db")
cursor = conn.cursor()
data = pd.read_csv("data.csv")
campus_data = pd.read_csv("campus_status.csv")

# ===== NLP (Similarity) =====
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(data["question"])

def get_answer(question):
    user_vec = vectorizer.transform([question])
    similarity = cosine_similarity(user_vec, X)
    
    idx = similarity.argmax()
    score = similarity[0][idx]

    if score > 0.3:
        return data.iloc[idx]["answer"]
    
    return None

# ===== CAMPUS STATUS =====
def check_campus_status_sql(question):
    conn = sqlite3.connect("campus.db")
    cursor = conn.cursor()

    question = question.lower().split()

    cursor.execute("SELECT * FROM kampus")
    rows = cursor.fetchall()

    for row in rows:
        nama, status, catatan = row
        nama_lower = nama.lower()

        for word in question:
            if word in nama_lower:
                return f"{nama} status: {status}, catatan: {catatan}"

    return None 

# ===== CREATE TABLE =====
cursor.execute("""
CREATE TABLE IF NOT EXISTS kampus (
    nama TEXT,
    status TEXT,
    catatan TEXT
)
""")

# ===== DATABASE SETUP =====
conn = sqlite3.connect("campus.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS kampus (
    nama TEXT,
    status TEXT,
    catatan TEXT
)
""")

cursor.execute("DELETE FROM kampus")

data_kampus = [
    ("Telkom University", "Sudah MoU", "Perlu next action plan"),
    ("ITB", "Sudah MoU", "Perlu diskusi lanjutan"),
    ("UGM", "On progress", "MoU dijadwalkan"),
    ("UI", "Rencana MoU", "Fokus use case"),
    ("Undip", "Belum MoU", "Tahap persiapan")
]

cursor.executemany("INSERT INTO kampus VALUES (?, ?, ?)", data_kampus)
conn.commit()

# ===== FAKE AI =====
def fake_ai_response(question):
    responses = [
        f"Pertanyaan '{question}' cukup menarik. Untuk informasi lebih lanjut, silakan cek portal kampus atau hubungi admin.",
        f"Saya memahami Anda menanyakan '{question}'. Saat ini sistem belum memiliki data spesifik, namun Anda dapat mengakses layanan akademik.",
        f"Untuk '{question}', disarankan untuk melihat informasi resmi dari kampus atau bertanya ke bagian terkait."
    ]
    return random.choice(responses)

# ===== UI =====
st.title("🎓 AI Campus Assistant")

user_input = st.text_input("Tanya sesuatu tentang kampus:")

# ===== MAIN LOGIC (SATU SAJA!) =====
if user_input:
    campus_answer = check_campus_status_sql(user_input)
    answer = get_answer(user_input)

    if campus_answer:
        st.write("🏫 (Campus AI):", campus_answer)

    elif answer:
        st.write("🤖 (Database):", answer)

    else:
        ai_ans = fake_ai_response(user_input)
        st.write("🤖 (AI):", ai_ans)