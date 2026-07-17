import sqlite3
import os
import pandas as pd

DATABASE = "data/database/recruiter.db"

# ==========================================
# Create Database
# ==========================================
def create_database():

    os.makedirs("data/database", exist_ok=True)

    conn = sqlite3.connect(DATABASE)

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS candidates (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        name TEXT,

        email TEXT,

        phone TEXT,

        skills TEXT,

        education TEXT,

        experience TEXT,

        projects TEXT,

        certifications TEXT,

        match_score REAL DEFAULT 0,

        status TEXT DEFAULT 'Pending'

    )
    """)

    conn.commit()
    conn.close()


# ==========================================
# Insert Candidate
# ==========================================
def insert_candidate(
    name,
    email,
    phone,
    skills,
    education,
    experience,
    projects,
    certifications,
    match_score=0,
    status="Pending"
):

    conn = sqlite3.connect(DATABASE)

    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO candidates (
        name,
        email,
        phone,
        skills,
        education,
        experience,
        projects,
        certifications,
        match_score,
        status
    )
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        name,
        email,
        phone,
        skills,
        education,
        experience,
        projects,
        certifications,
        match_score,
        status
    ))

    conn.commit()
    conn.close()


# ==========================================
# Get All Candidates
# ==========================================
def get_all_candidates():

    conn = sqlite3.connect(DATABASE)

    df = pd.read_sql_query(
        "SELECT * FROM candidates",
        conn
    )

    conn.close()

    return df


# ==========================================
# Delete Candidate
# ==========================================
def delete_candidate(candidate_id):

    conn = sqlite3.connect(DATABASE)

    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM candidates WHERE id=?",
        (candidate_id,)
    )

    conn.commit()
    conn.close()


# ==========================================
# Update Candidate Status
# ==========================================
def update_status(candidate_id, status):

    conn = sqlite3.connect(DATABASE)

    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE candidates
        SET status=?
        WHERE id=?
        """,
        (status, candidate_id)
    )

    conn.commit()
    conn.close()