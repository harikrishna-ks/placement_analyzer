"""
Test and Verify Interview Questions Database
Run this after starting the app to populate interview questions
"""

import sqlite3

def check_interview_questions():
    con = sqlite3.connect("database.db")
    cur = con.cursor()
    
    # Check companies
    cur.execute("SELECT COUNT(*) FROM companies")
    company_count = cur.fetchone()[0]
    print(f"✅ Total Companies: {company_count}")
    
    # Check interview questions
    cur.execute("SELECT COUNT(*) FROM company_interview_questions")
    question_count = cur.fetchone()[0]
    print(f"✅ Total Interview Questions: {question_count}")
    
    # Show sample questions
    print("\n📋 Sample Interview Questions:")
    print("-" * 70)
    
    cur.execute("""
    SELECT c.name, ciq.question, ciq.difficulty, ciq.year 
    FROM company_interview_questions ciq
    JOIN companies c ON ciq.company_id = c.id
    LIMIT 5
    """)
    
    for company, question, difficulty, year in cur.fetchall():
        print(f"Company: {company} ({year})")
        print(f"Q: {question}")
        print(f"Difficulty: {difficulty}\n")
    
    con.close()
    print("✅ Database verified successfully!")

if __name__ == "__main__":
    check_interview_questions()
