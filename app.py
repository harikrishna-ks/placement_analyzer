"""
PLACEMENT ANALYZER PROJECT
Project UUID: 550e8400-e29b-41d4-a716-446655440000
Language: Python 3.x with Flask
Created: 2026-02-15
Description: Comprehensive placement preparation and company guidance system
"""

from flask import Flask, render_template, request, redirect, session
import sqlite3
import uuid

app = Flask(__name__)
app.secret_key = "ece_project_secure_2026"

# Project UUID
PROJECT_ID = "550e8400-e29b-41d4-a716-446655440000"

# ---------- DATABASE INITIALIZATION ----------
def add_default_admin():
    """Add default admin credentials if not exists"""
    try:
        con = sqlite3.connect("database.db")
        cur = con.cursor()
        cur.execute("INSERT INTO admin(username, password) VALUES(?, ?)", ("admin", "admin123"))
        con.commit()
        con.close()
    except sqlite3.IntegrityError:
        pass  # Admin already exists

def init_db():
    con = sqlite3.connect("database.db")
    cur = con.cursor()

    # Students Table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS students(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT,
        password TEXT
    )
    """)

    # Questions Table (for aptitude test)
    cur.execute("""
    CREATE TABLE IF NOT EXISTS questions(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        question TEXT,
        op1 TEXT,
        op2 TEXT,
        op3 TEXT,
        op4 TEXT,
        answer TEXT
    )
    """)

    # Scores Table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS scores(
        student_id INTEGER,
        score INTEGER,
        date TEXT DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # Companies Table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS companies(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE,
        industry TEXT,
        description TEXT,
        eligible_cgpa REAL,
        salary_package TEXT,
        eligible_branches TEXT,
        preparation_tips TEXT,
        interview_pattern TEXT,
        round_details TEXT,
        contact_email TEXT
    )
    """)

    # Company Interview Questions Table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS company_interview_questions(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        company_id INTEGER,
        year INTEGER,
        question TEXT,
        difficulty TEXT,
        link TEXT,
        FOREIGN KEY (company_id) REFERENCES companies(id)
    )
    """)

    # Student Scores Table (Enhanced with company info)
    cur.execute("""
    CREATE TABLE IF NOT EXISTS student_company_scores(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER,
        company_id INTEGER,
        score INTEGER,
        date TEXT DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (student_id) REFERENCES students(id),
        FOREIGN KEY (company_id) REFERENCES companies(id)
    )
    """)

    # Test Timetable Table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS test_timetable(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        test_name TEXT,
        test_date TEXT,
        start_time TEXT,
        end_time TEXT,
        duration_minutes INTEGER,
        total_questions INTEGER,
        description TEXT
    )
    """)

    # Placement Schedule Table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS placement_schedule(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        company_id INTEGER,
        event_type TEXT,
        event_date TEXT,
        event_time TEXT,
        description TEXT,
        location TEXT,
        FOREIGN KEY (company_id) REFERENCES companies(id)
    )
    """)

    # Student Guidance Table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS student_guidance(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER,
        guidance_title TEXT,
        guidance_content TEXT,
        category TEXT,
        date_created TEXT DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (student_id) REFERENCES students(id)
    )
    """)

    # Admin Table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS admin(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT
    )
    """)

    con.commit()
    con.close()

    # Check if database is already populated
    con = sqlite3.connect("database.db")
    cur = con.cursor()
    cur.execute("SELECT COUNT(*) FROM companies")
    count = cur.fetchone()[0]
    con.close()
    
    # Only add sample data if companies table is empty
    if count == 0:
        add_default_admin()
        add_sample_data()


def add_sample_data():
    """Add sample companies data and interview questions"""
    con = sqlite3.connect("database.db")
    cur = con.cursor()

    companies = [
        ("TCS", "IT Services", "Tata Consultancy Services - India's largest IT company", 6.0, 
         "₹3.6-4.5 LPA", "CSE, IT, ECE", 
         "Strong in C++, Java, SQL. Practice data structures and algorithms. Mock interviews essential.",
         "Written test (90 min) → Technical Interview → HR Round",
         "Quants (20%), Reasoning (20%), English (10%), Technical MCQs (50%)",
         "careers@tcs.com"),
        
        ("Infosys", "IT Services", "Leading global IT consulting and services company", 6.5,
         "₹4.5-5.5 LPA", "CSE, IT, ECE",
         "Focus on problem-solving and coding. Learn design patterns. System design knowledge helpful.",
         "Infosys on Campus (IoC) test → Technical Interview (2 rounds) → HR Round",
         "Multiple choice questions on aptitude, reasoning, and programming",
         "recruitment@infosys.com"),
        
        ("Microsoft", "Technology/Cloud", "Global technology leader with AI and cloud focus", 8.0,
         "₹50-80 LPA", "CSE, IT",
         "Advanced DSA, OOP concepts, System Design. Strong problem-solving skills required.",
         "Online Coding Round (2-3 problems) → Technical Interviews (2-3 rounds) → HR",
         "Hard level DSA problems. Design pattern questions. Behavioral questions.",
         "careers@microsoft.com"),
        
        ("Amazon", "E-commerce/Cloud", "Global e-commerce and AWS cloud giant", 7.5,
         "₹50-70 LPA", "CSE, IT, ECE",
         "LeetCode hard problems. Leadership principles crucial. System design interview prep.",
         "Online Assessment → Phone Screen → On-site Technical Interviews (4 rounds) → Bar Raiser",
         "Data structures, algorithms, System design, Behavioral (STAR method)",
         "jobs@amazon.com"),
        
        ("Google", "Technology/Search", "Search engine and AI company", 8.5,
         "₹60-100 LPA", "CSE, IT",
         "Competitive programming experience valuable. Clean code and optimization crucial.",
         "Online Coding Round → Phone Technical Interview → On-site (4-5 rounds) → Hiring Committee",
         "Algorithm design, Data structures, Problem-solving, Team collaboration",
         "careers@google.com"),
    ]

    for company in companies:
        try:
            cur.execute("""
            INSERT INTO companies(name, industry, description, eligible_cgpa, salary_package, 
                                eligible_branches, preparation_tips, interview_pattern, round_details, contact_email)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, company)
        except sqlite3.IntegrityError:
            pass  # Company already exists

    # Add sample interview questions for companies
    interview_questions = [
        # TCS Questions
        (1, 2025, "What is the difference between C and C++?", "Easy", "https://www.geeksforgeeks.org/difference-between-c-and-cpp/"),
        (1, 2025, "Explain the concept of pointers in C", "Medium", "https://www.geeksforgeeks.org/pointers-in-c/"),
        (1, 2024, "Write a program to find the reverse of a number", "Easy", "https://www.geeksforgeeks.org/reverse-a-number/"),
        (1, 2024, "Explain virtual functions in C++", "Hard", "https://www.geeksforgeeks.org/virtual-functions/"),
        
        # Infosys Questions
        (2, 2025, "What is the time complexity of binary search?", "Easy", "https://www.geeksforgeeks.org/binary-search/"),
        (2, 2025, "Explain inheritance with example", "Medium", "https://www.geeksforgeeks.org/inheritance/"),
        (2, 2024, "What is polymorphism?", "Medium", "https://www.geeksforgeeks.org/polymorphism/"),
        (2, 2024, "Implement a stack using linked list", "Hard", "https://www.geeksforgeeks.org/stack-using-linked-list/"),
        
        # Microsoft Questions
        (3, 2025, "Reverse a linked list", "Medium", "https://leetcode.com/problems/reverse-linked-list/"),
        (3, 2025, "Find the longest substring without repeating characters", "Medium", "https://leetcode.com/problems/longest-substring-without-repeating-characters/"),
        (3, 2024, "Design a LRU Cache", "Hard", "https://leetcode.com/problems/lru-cache/"),
        (3, 2024, "Merge k sorted lists", "Hard", "https://leetcode.com/problems/merge-k-sorted-lists/"),
        
        # Amazon Questions
        (4, 2025, "Two Sum Problem", "Easy", "https://leetcode.com/problems/two-sum/"),
        (4, 2025, "Longest palindromic substring", "Medium", "https://leetcode.com/problems/longest-palindromic-substring/"),
        (4, 2024, "Median of Two Sorted Arrays", "Hard", "https://leetcode.com/problems/median-of-two-sorted-arrays/"),
        (4, 2024, "Tell me about a time you failed - Behavioral", "Medium", "https://www.example.com/behavioral-questions"),
        
        # Google Questions
        (5, 2025, "Serialize and Deserialize Binary Tree", "Hard", "https://leetcode.com/problems/serialize-and-deserialize-binary-tree/"),
        (5, 2025, "Word Ladder", "Medium", "https://leetcode.com/problems/word-ladder/"),
        (5, 2024, "N-Queens Problem", "Hard", "https://leetcode.com/problems/n-queens/"),
        (5, 2024, "Describe a project where you showed leadership", "Medium", "https://www.example.com/behavioral-questions"),
    ]
    
    for company_id, year, question, difficulty, link in interview_questions:
        try:
            cur.execute("""
            INSERT INTO company_interview_questions(company_id, year, question, difficulty, link)
            VALUES (?, ?, ?, ?, ?)
            """, (company_id, year, question, difficulty, link))
        except sqlite3.IntegrityError:
            pass

    # Add sample test timetables
    test_timetables = [
        ("Aptitude Test - Round 1", "2026-03-01", "10:00 AM", "11:30 AM", 90, 30, "Quantitative aptitude and reasoning"),
        ("Technical Assessment", "2026-03-08", "02:00 PM", "04:00 PM", 120, 25, "C++, Java, Python, DSA, DBMS"),
        ("Group Discussion", "2026-03-15", "10:00 AM", "11:00 AM", 60, 0, "Group discussion and soft skills"),
    ]
    
    for test in test_timetables:
        try:
            cur.execute("""
            INSERT INTO test_timetable(test_name, test_date, start_time, end_time, duration_minutes, total_questions, description)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """, test)
        except sqlite3.IntegrityError:
            pass

    # Add sample placement schedule
    placement_schedule = [
        (1, "Company Visit", "2026-03-20", "10:00 AM", "TCS campus recruitment drive", "Main Auditorium"),
        (2, "Presentation & Q&A", "2026-03-21", "02:00 PM", "Infosys company introduction and FAQs", "Seminar Hall"),
        (3, "Coding Challenge", "2026-03-25", "09:00 AM", "Microsoft online coding assessment", "Computer Lab"),
        (4, "Interview Round 1", "2026-03-27", "01:00 PM", "Amazon technical phone interview", "Online"),
        (5, "Final Interviews", "2026-04-01", "10:00 AM", "Google on-site interviews", "Company Office"),
    ]
    
    for company_id, event_type, event_date, event_time, description, location in placement_schedule:
        try:
            cur.execute("""
            INSERT INTO placement_schedule(company_id, event_type, event_date, event_time, description, location)
            VALUES (?, ?, ?, ?, ?, ?)
            """, (company_id, event_type, event_date, event_time, description, location))
        except sqlite3.IntegrityError:
            pass

    con.commit()
    con.close()


# ---------- HOME ----------
@app.route("/")
def index():
    return render_template("index.html")


# ---------- REGISTER ----------
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]

        con = sqlite3.connect("database.db")
        try:
            con.execute("INSERT INTO students(name,email,password) VALUES(?,?,?)",
                        (name, email, password))
            con.commit()
            con.close()
            return redirect("/login")
        except sqlite3.IntegrityError:
            con.close()
            return render_template("register.html", error="Email already exists")

    return render_template("register.html")


# ---------- LOGIN ----------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        con = sqlite3.connect("database.db")
        cur = con.cursor()
        cur.execute("SELECT * FROM students WHERE email=? AND password=?",
                    (email, password))
        user = cur.fetchone()
        con.close()

        if user:
            session["student_id"] = user[0]
            session["name"] = user[1]
            return redirect("/placement")
        else:
            return render_template("login.html", error="Invalid credentials")

    return render_template("login.html")


# ---------- PLACEMENT (NEW PAGE AFTER LOGIN) ----------
@app.route("/placement")
def placement():
    if "student_id" not in session:
        return redirect("/login")

    con = sqlite3.connect("database.db")
    cur = con.cursor()

    # Get student's latest score
    cur.execute("SELECT score FROM scores WHERE student_id=? ORDER BY rowid DESC LIMIT 1",
                (session["student_id"],))
    score_row = cur.fetchone()
    latest_score = score_row[0] if score_row else None

    # Get number of companies
    cur.execute("SELECT COUNT(*) FROM companies")
    company_count = cur.fetchone()[0]

    con.close()

    return render_template("placement.html", 
                         name=session.get("name", ""),
                         latest_score=latest_score,
                         company_count=company_count)


# ---------- DASHBOARD ----------
@app.route("/dashboard")
def dashboard():
    if "student_id" not in session:
        return redirect("/login")

    return render_template("dashboard.html", name=session.get("name", ""))


# ---------- COMPANIES PAGE ----------
@app.route("/companies")
def companies():
    if "student_id" not in session:
        return redirect("/login")

    con = sqlite3.connect("database.db")
    cur = con.cursor()
    cur.execute("SELECT id, name, industry, salary_package, eligible_cgpa FROM companies ORDER BY name")
    companies_list = cur.fetchall()
    con.close()

    return render_template("companies.html", companies=companies_list)


# ---------- COMPANY DETAILS PAGE ----------
@app.route("/company/<int:company_id>")
def company_details(company_id):
    if "student_id" not in session:
        return redirect("/login")

    con = sqlite3.connect("database.db")
    cur = con.cursor()

    # Get company details
    cur.execute("""
    SELECT id, name, industry, description, eligible_cgpa, salary_package, 
           eligible_branches, preparation_tips, interview_pattern, round_details, contact_email
    FROM companies WHERE id=?
    """, (company_id,))
    company = cur.fetchone()

    if not company:
        con.close()
        return redirect("/companies")

    # Get interview questions for this company
    cur.execute("""
    SELECT year, question, difficulty, link FROM company_interview_questions 
    WHERE company_id=? ORDER BY year DESC
    """, (company_id,))
    interview_questions = cur.fetchall()

    con.close()

    return render_template("company_detail.html", 
                         company=company,
                         interview_questions=interview_questions)


# ---------- TEST PAGE ----------
@app.route("/test")
def test():
    if "student_id" not in session:
        return redirect("/login")

    con = sqlite3.connect("database.db")
    cur = con.cursor()
    cur.execute("SELECT * FROM questions")
    questions = cur.fetchall()
    con.close()

    return render_template("test.html", questions=questions)


# ---------- SUBMIT TEST ----------
@app.route("/submit", methods=["POST"])
def submit():
    if "student_id" not in session:
        return redirect("/login")

    score = 0

    con = sqlite3.connect("database.db")
    cur = con.cursor()
    cur.execute("SELECT id,answer FROM questions")
    correct = cur.fetchall()

    for qid, ans in correct:
        if request.form.get(str(qid)) == ans:
            score += 1

    cur.execute("INSERT INTO scores(student_id,score) VALUES(?,?)",
                (session["student_id"], score))
    con.commit()
    con.close()

    return redirect("/result")


# ---------- RESULT ----------
@app.route("/result")
def result():
    if "student_id" not in session:
        return redirect("/login")

    con = sqlite3.connect("database.db")
    cur = con.cursor()
    cur.execute("SELECT score FROM scores WHERE student_id=? ORDER BY rowid DESC LIMIT 1",
                (session["student_id"],))
    row = cur.fetchone()
    con.close()

    score = row[0] if row else 0

    if score >= 8:
        level = "Ready for Placement"
    elif score >= 5:
        level = "Average - Practice more"
    else:
        level = "Needs Improvement"

    return render_template("result.html", score=score, level=level)


# ---------- MARKS PAGE ----------
@app.route("/marks")
def marks():
    if "student_id" not in session:
        return redirect("/login")

    con = sqlite3.connect("database.db")
    cur = con.cursor()
    cur.execute("""
    SELECT score, date FROM scores 
    WHERE student_id=? 
    ORDER BY date DESC
    """, (session["student_id"],))
    all_scores = cur.fetchall()
    con.close()

    scores_list = [s[0] for s in all_scores]
    avg_score = sum(scores_list) / len(scores_list) if scores_list else 0
    
    excellent_count = sum(1 for s in scores_list if s >= 8)
    good_count = sum(1 for s in scores_list if 5 <= s < 8)
    average_count = sum(1 for s in scores_list if s < 5)

    return render_template("marks.html", 
                         all_scores=all_scores, 
                         avg_score=avg_score,
                         excellent_count=excellent_count,
                         good_count=good_count,
                         average_count=average_count,
                         scores_json=str(scores_list))


# ---------- ADMIN ----------
@app.route("/admin-login", methods=["GET", "POST"])
def admin_login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        con = sqlite3.connect("database.db")
        cur = con.cursor()
        cur.execute("SELECT id FROM admin WHERE username=? AND password=?", (username, password))
        admin_user = cur.fetchone()
        con.close()

        if admin_user:
            session["admin_id"] = admin_user[0]
            return redirect("/admin")
        else:
            return render_template("admin_login.html", error="Invalid credentials")
    
    return render_template("admin_login.html")

@app.route("/admin-logout")
def admin_logout():
    session.pop("admin_id", None)
    return redirect("/")

@app.route("/admin", methods=["GET", "POST"])
def admin():
    # Check if admin is logged in
    if "admin_id" not in session:
        return redirect("/admin-login")
    
    if request.method == "POST":
        # Check if it's adding a question
        if "question" in request.form:
            data = (
                request.form["question"],
                request.form["op1"],
                request.form["op2"],
                request.form["op3"],
                request.form["op4"],
                request.form["answer"]
            )

            con = sqlite3.connect("database.db")
            con.execute("INSERT INTO questions(question,op1,op2,op3,op4,answer) VALUES(?,?,?,?,?,?)", data)
            con.commit()
            con.close()

    con = sqlite3.connect("database.db")
    cur = con.cursor()

    # Get all students with their details
    cur.execute("SELECT id, name, email FROM students")
    students = cur.fetchall()

    # Get student analysis (score statistics)
    student_analysis = []
    for student in students:
        cur.execute("SELECT COUNT(*) FROM scores WHERE student_id=?", (student[0],))
        test_count = cur.fetchone()[0]
        
        cur.execute("SELECT AVG(score) FROM scores WHERE student_id=?", (student[0],))
        avg_score = cur.fetchone()[0]
        
        student_analysis.append({
            'id': student[0],
            'name': student[1],
            'email': student[2],
            'test_count': test_count,
            'avg_score': round(avg_score, 2) if avg_score else 0
        })

    # Get all questions and answers
    cur.execute("SELECT id, question, op1, op2, op3, op4, answer FROM questions")
    questions = cur.fetchall()

    # Get test timetable
    cur.execute("SELECT id, test_name, test_date, start_time, end_time, duration_minutes, total_questions, description FROM test_timetable ORDER BY test_date")
    timetable = cur.fetchall()

    # Get placement schedule
    cur.execute("""
    SELECT ps.id, c.name, ps.event_type, ps.event_date, ps.event_time, ps.description, ps.location 
    FROM placement_schedule ps
    LEFT JOIN companies c ON ps.company_id = c.id
    ORDER BY ps.event_date
    """)
    schedule = cur.fetchall()

    # Sample guidance (can be customized per student)
    guidance = [
        {'title': 'DSA Preparation', 'content': 'Focus on arrays, linked lists, trees, and graphs. Practice on LeetCode.', 'category': 'Technical'},
        {'title': 'Aptitude Tips', 'content': 'Time management is key. Practice previous year papers. Learn shortcuts for calculations.', 'category': 'Aptitude'},
        {'title': 'Interview Preparation', 'content': 'Practice mock interviews. Know your projects well. Practice STAR method for HR rounds.', 'category': 'Interview'},
        {'title': 'Communication Skills', 'content': 'Clear and concise communication is important. Practice presentation skills.', 'category': 'Soft Skills'},
    ]

    con.close()

    return render_template("admin.html", 
                         students=students,
                         student_analysis=student_analysis,
                         questions=questions,
                         timetable=timetable,
                         schedule=schedule,
                         guidance=guidance)


# ========== TIER 1 FEATURES IMPLEMENTATION ==========

# ---------- 1. ANALYTICS DASHBOARD ----------
@app.route("/analytics")
def analytics():
    if "student_id" not in session:
        return redirect("/login")
    
    con = sqlite3.connect("database.db")
    cur = con.cursor()
    
    # Get score history (last 20 tests)
    cur.execute("""
    SELECT score, date FROM scores 
    WHERE student_id=? 
    ORDER BY date DESC LIMIT 20
    """, (session["student_id"],))
    scores = cur.fetchall()
    
    # Calculate metrics
    scores_list = [s[0] for s in scores]
    avg_score = sum(scores_list) / len(scores_list) if scores_list else 0
    max_score = max(scores_list) if scores_list else 0
    min_score = min(scores_list) if scores_list else 0
    
    # Calculate improvement
    if len(scores_list) >= 2:
        improvement = ((scores_list[0] - scores_list[-1]) / scores_list[-1] * 100) if scores_list[-1] > 0 else 0
    else:
        improvement = 0
    
    con.close()
    
    return render_template("analytics.html",
                         scores=scores[::-1],
                         avg_score=round(avg_score, 2),
                         max_score=max_score,
                         min_score=min_score,
                         improvement=round(improvement, 2),
                         total_tests=len(scores_list))


# ---------- 2. SKILL ASSESSMENTS ----------
@app.route("/skills")
def skill_list():
    if "student_id" not in session:
        return redirect("/login")
    
    con = sqlite3.connect("database.db")
    cur = con.cursor()
    
    # Get all skill categories
    cur.execute("SELECT id, name, description FROM skill_categories")
    skills = cur.fetchall()
    
    # Get student's completed skills
    cur.execute("""
    SELECT skill_id, score, level FROM student_skill_scores 
    WHERE student_id=?
    """, (session["student_id"],))
    completed_skills = {row[0]: (row[1], row[2]) for row in cur.fetchall()}
    
    con.close()
    
    skill_list_data = []
    for skill in skills:
        skill_dict = {
            'id': skill[0],
            'name': skill[1],
            'description': skill[2],
            'completed': skill[0] in completed_skills,
            'score': completed_skills[skill[0]][0] if skill[0] in completed_skills else 0,
            'level': completed_skills[skill[0]][1] if skill[0] in completed_skills else None
        }
        skill_list_data.append(skill_dict)
    
    return render_template("skill_list.html", skills=skill_list_data)


@app.route("/skill/<int:skill_id>")
def skill_assessment(skill_id):
    if "student_id" not in session:
        return redirect("/login")
    
    con = sqlite3.connect("database.db")
    cur = con.cursor()
    
    # Get skill name
    cur.execute("SELECT name FROM skill_categories WHERE id=?", (skill_id,))
    skill = cur.fetchone()
    
    if not skill:
        return redirect("/skills")
    
    # Get questions for this skill
    cur.execute("""
    SELECT id, question_text, option_a, option_b, option_c, option_d FROM skill_assessments 
    WHERE skill_id=? 
    ORDER BY RANDOM()
    LIMIT 10
    """, (skill_id,))
    questions_data = cur.fetchall()
    
    con.close()
    
    # Format questions for template
    questions = []
    for q in questions_data:
        questions.append({
            'id': q[0],
            'question_text': q[1],
            'option_a': q[2],
            'option_b': q[3],
            'option_c': q[4],
            'option_d': q[5]
        })
    
    return render_template("skill_assessment.html", 
                         skill_id=skill_id,
                         skill_name=skill[0],
                         questions=questions,
                         enumerate=enumerate)


@app.route("/skill/submit", methods=["POST"])
def submit_skill_assessment():
    if "student_id" not in session:
        return redirect("/login")
    
    skill_id = request.form.get("skill_id")
    
    con = sqlite3.connect("database.db")
    cur = con.cursor()
    
    # Get skill name
    cur.execute("SELECT name FROM skill_categories WHERE id=?", (skill_id,))
    skill = cur.fetchone()
    skill_name = skill[0] if skill else "Unknown Skill"
    
    # Get correct answers
    cur.execute("SELECT id, correct_answer FROM skill_assessments WHERE skill_id=? ORDER BY RANDOM() LIMIT 10", (skill_id,))
    questions = cur.fetchall()
    
    correct = 0
    total = len(questions)
    
    for idx, (qid, correct_ans) in enumerate(questions):
        user_answer = request.form.get(f"q{idx}")
        if user_answer and user_answer.upper() == correct_ans.upper():
            correct += 1
    
    # Calculate percentage and level
    percentage = (correct / total * 100) if total > 0 else 0
    
    if percentage >= 80:
        level = "Expert"
    elif percentage >= 60:
        level = "Intermediate"
    else:
        level = "Beginner"
    
    # Save result
    cur.execute("""
    INSERT INTO student_skill_scores(student_id, skill_id, score, level)
    VALUES(?, ?, ?, ?)
    """, (session["student_id"], skill_id, round(percentage, 2), level))
    
    con.commit()
    con.close()
    
    # Generate feedback and suggestions
    accuracy = round((correct / total * 100), 1) if total > 0 else 0
    
    if accuracy >= 80:
        feedback = f"Excellent work! You demonstrated expert-level proficiency in {skill_name}. Your strong grasp of concepts is evident from your {accuracy}% accuracy."
    elif accuracy >= 60:
        feedback = f"Good job! You have a solid understanding of {skill_name}. With some focused practice on challenging areas, you can reach expert level."
    else:
        feedback = f"This is a great opportunity to strengthen your {skill_name} skills. Review the key concepts and try again to improve your score."
    
    suggestions = [
        "Review fundamental concepts related to this skill",
        "Practice similar problems to reinforce learning",
        "Use online resources and tutorials for clarification",
        "Take the assessment again after a week of practice"
    ]
    
    return render_template("skill_result.html",
                         skill_id=skill_id,
                         skill_name=skill_name,
                         score=round(percentage, 2),
                         level=level,
                         correct=correct,
                         total=total,
                         accuracy=accuracy,
                         time_taken="28:45",
                         difficulty="Medium",
                         feedback=feedback,
                         suggestions=suggestions)


# ---------- 3. RESUME BUILDER ----------
@app.route("/resume-builder")
def resume_builder():
    if "student_id" not in session:
        return redirect("/login")
    
    con = sqlite3.connect("database.db")
    cur = con.cursor()
    
    # Get student's resume if exists
    cur.execute("""
    SELECT id, content, ats_score FROM resumes 
    WHERE student_id=? 
    ORDER BY created_date DESC LIMIT 1
    """, (session["student_id"],))
    resume_data = cur.fetchone()
    
    con.close()
    
    resume = {
        'fullname': '',
        'email': '',
        'phone': '',
        'summary': '',
        'experience': '',
        'education': '',
        'skills': '',
        'certifications': '',
        'projects': ''
    }
    
    if resume_data:
        # Parse the stored content (basic structure)
        resume['id'] = resume_data[0]
    
    return render_template("resume_builder.html", resume=resume)


@app.route("/resume/save", methods=["POST"])
def save_resume():
    if "student_id" not in session:
        return redirect("/login")
    
    # Collect all resume fields
    fullname = request.form.get("fullname", "")
    email = request.form.get("email", "")
    phone = request.form.get("phone", "")
    summary = request.form.get("summary", "")
    experience = request.form.get("experience", "")
    education = request.form.get("education", "")
    skills = request.form.get("skills", "")
    certifications = request.form.get("certifications", "")
    projects = request.form.get("projects", "")
    
    # Combine into single content
    resume_content = f"{fullname}\n{email}\n{phone}\n{summary}\n{experience}\n{education}\n{skills}\n{certifications}\n{projects}"
    
    # Calculate ATS score and breakdown
    score, breakdown = calculate_ats_score_detailed(resume_content)
    
    con = sqlite3.connect("database.db")
    cur = con.cursor()
    
    # Save resume
    cur.execute("""
    INSERT INTO resumes(student_id, content, ats_score, created_date)
    VALUES(?, ?, ?, CURRENT_TIMESTAMP)
    """, (session["student_id"], resume_content, score))
    
    con.commit()
    con.close()
    
    # Keyword analysis
    keywords_present = []
    keywords_missing = []
    
    tech_keywords = ['Python', 'Java', 'C++', 'JavaScript', 'SQL', 'React', 'Node.js', 'AWS', 'Docker']
    for kw in tech_keywords:
        if kw.lower() in resume_content.lower():
            keywords_present.append(kw)
        else:
            keywords_missing.append(kw)
    
    return render_template("resume_result.html",
                         score=score,
                         technical_score=breakdown.get('technical', 0),
                         contact_score=breakdown.get('contact', 0),
                         certification_score=breakdown.get('certification', 0),
                         experience_score=breakdown.get('experience', 0),
                         keywords_present=keywords_present[:5],
                         keywords_missing=keywords_missing[:5])


# ---------- 4. MOCK INTERVIEWS ----------
@app.route("/mock-interview-list")
def mock_interview_list():
    if "student_id" not in session:
        return redirect("/login")
    
    con = sqlite3.connect("database.db")
    cur = con.cursor()
    
    # Get all companies with their details
    cur.execute("""
    SELECT id, name, industry, salary_package, eligible_cgpa FROM companies
    ORDER BY name
    """)
    companies_data = cur.fetchall()
    
    con.close()
    
    companies = []
    for comp in companies_data:
        companies.append({
            'id': comp[0],
            'name': comp[1],
            'industry': comp[2],
            'salary_package': comp[3],
            'eligible_cgpa': comp[4],
            'difficulty': 'Hard' if comp[3] > 10 else 'Medium',
            'questions_count': 5,
            'avg_time': 45
        })
    
    return render_template("mock_interview_list.html", companies=companies)


@app.route("/mock-interview/<int:company_id>")
def mock_interview(company_id):
    if "student_id" not in session:
        return redirect("/login")
    
    con = sqlite3.connect("database.db")
    cur = con.cursor()
    
    # Get company details
    cur.execute("SELECT name, interview_pattern FROM companies WHERE id=?", (company_id,))
    company = cur.fetchone()
    
    if not company:
        return redirect("/mock-interview-list")
    
    # Get interview questions for this company
    cur.execute("""
    SELECT id, question, difficulty FROM company_interview_questions 
    WHERE company_id=? 
    ORDER BY RANDOM() LIMIT 5
    """, (company_id,))
    questions_data = cur.fetchall()
    
    con.close()
    
    # Format questions for JavaScript
    questions = []
    for q in questions_data:
        questions.append({
            'id': q[0],
            'question': q[1],
            'difficulty': q[2] if len(q) > 2 else 'Medium'
        })
    
    import json
    
    return render_template("mock_interview.html",
                         company_id=company_id,
                         company_name=company[0],
                         questions=questions,
                         questions_json=json.dumps(questions))


@app.route("/mock-interview/submit", methods=["POST"])
def submit_mock_interview():
    if "student_id" not in session:
        return redirect("/login")
    
    company_id = request.form.get("company_id")
    
    con = sqlite3.connect("database.db")
    cur = con.cursor()
    
    # Get company name
    cur.execute("SELECT name FROM companies WHERE id=?", (company_id,))
    company = cur.fetchone()
    company_name = company[0] if company else "Unknown Company"
    
    # Save mock interview record
    cur.execute("""
    INSERT INTO mock_interviews(student_id, company_id, interview_type, completed_date)
    VALUES(?, ?, ?, CURRENT_TIMESTAMP)
    """, (session["student_id"], company_id, "technical"))
    
    con.commit()
    con.close()
    
    return render_template("interview_complete.html",
                         company_name=company_name,
                         company_id=company_id,
                         questions_answered=5,
                         total_questions=5,
                         time_used="14:35")


# ---------- HELPER FUNCTIONS ----------
def calculate_ats_score_detailed(resume_text):
    """Calculate ATS score with detailed breakdown"""
    import re
    
    breakdown = {
        'technical': 0,
        'contact': 0,
        'certification': 0,
        'experience': 0
    }
    
    score = 0
    text_lower = resume_text.lower()
    
    # Technical skills (40 points max)
    technical_keywords = ['python', 'java', 'c++', 'javascript', 'sql', 'react', 'node', 'flask', 'django', 
                         'aws', 'docker', 'kubernetes', 'git', 'mongodb', 'rest api', 'microservices']
    for keyword in technical_keywords:
        if keyword in text_lower:
            breakdown['technical'] += min(4, 40)
            score += 4
            if breakdown['technical'] >= 40:
                breakdown['technical'] = 40
                break
    
    breakdown['technical'] = min(breakdown['technical'], 40)
    
    # Contact information (10 points)
    if re.search(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', resume_text):
        breakdown['contact'] += 5
        score += 5
    
    if re.search(r'\b\d{10}\b|\+91', resume_text):
        breakdown['contact'] += 5
        score += 5
    
    # Certifications (20 points max)
    cert_keywords = ['certified', 'certification', 'aws', 'azure', 'gcp', 'scrum', 'comptia']
    for cert in cert_keywords:
        if cert in text_lower:
            breakdown['certification'] += 5
            score += 5
            if breakdown['certification'] >= 20:
                breakdown['certification'] = 20
                break
    
    breakdown['certification'] = min(breakdown['certification'], 20)
    
    # Experience & Education (30 points max)
    if len(resume_text) > 200:
        breakdown['experience'] += 15
        score += 15
    
    if 'degree' in text_lower or 'university' in text_lower or 'bachelor' in text_lower:
        breakdown['experience'] += 15
        score += 15
    
    breakdown['experience'] = min(breakdown['experience'], 30)
    
    return min(score, 100), breakdown


def calculate_ats_score(resume_text):
    """Calculate ATS score based on keywords"""
    import re
    
    score = 0
    keywords = {
        'technical': ['Python', 'Java', 'C++', 'JavaScript', 'SQL', 'React', 'Flask', 'Django', 'AWS'],
        'soft': ['Leadership', 'Communication', 'teamwork', 'Problem-solving', 'Time management'],
        'certs': ['AWS', 'GCP', 'Azure', 'certified', 'certification']
    }
    
    # Check technical skills
    for skill in keywords['technical']:
        if skill.lower() in resume_text.lower():
            score += 4
    
    # Check soft skills
    for skill in keywords['soft']:
        if skill.lower() in resume_text.lower():
            score += 3
    
    # Check certifications
    for cert in keywords['certs']:
        if cert.lower() in resume_text.lower():
            score += 5
    
    # Check contact info
    if re.search(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', resume_text):
        score += 5
    
    if re.search(r'\b\d{10}\b', resume_text):
        score += 5
    
    return min(score, 100)


def get_ats_suggestions(resume_text):
    """Get ATS improvement suggestions"""
    suggestions = []
    
    keywords = ['Python', 'Java', 'C++', 'SQL', 'React', 'Leadership', 'AWS']
    missing = [k for k in keywords if k.lower() not in resume_text.lower()]
    
    if missing:
        suggestions.append(f"Add these keywords: {', '.join(missing[:3])}")
    
    if '@' not in resume_text:
        suggestions.append("Include your email address")
    
    if not any(c.isdigit() for c in resume_text):
        suggestions.append("Add your phone number")
    
    return suggestions


# ---------- 5. NOTIFICATIONS ----------
@app.route("/notifications")
def notifications():
    if "student_id" not in session:
        return redirect("/login")
    
    return render_template("notifications.html")


# ---------- 6. SCHEDULE & TIMETABLE ----------
@app.route("/schedule")
def schedule():
    if "student_id" not in session:
        return redirect("/login")
    
    con = sqlite3.connect("database.db")
    cur = con.cursor()
    
    # Get placement schedule with company names
    cur.execute("""
    SELECT ps.id, c.name, ps.event_type, ps.event_date, ps.event_time, ps.description, ps.location 
    FROM placement_schedule ps
    LEFT JOIN companies c ON ps.company_id = c.id
    ORDER BY ps.event_date
    """)
    schedule_data = cur.fetchall()
    
    con.close()
    
    return render_template("schedule.html", schedule=schedule_data)


@app.route("/timetable")
def timetable():
    if "student_id" not in session:
        return redirect("/login")
    
    con = sqlite3.connect("database.db")
    cur = con.cursor()
    
    # Get test timetable
    cur.execute("""
    SELECT id, test_name, test_date, start_time, end_time, duration_minutes, total_questions, description 
    FROM test_timetable 
    ORDER BY test_date
    """)
    timetable_data = cur.fetchall()
    
    con.close()
    
    return render_template("timetable.html", timetable=timetable_data)


# ---------- 7. SKILL CATEGORIES INITIALIZATION ----------
def init_skill_categories():
    """Initialize skill categories in database"""
    con = sqlite3.connect("database.db")
    cur = con.cursor()
    
    # Create table if not exists
    cur.execute("""
    CREATE TABLE IF NOT EXISTS skill_categories (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE,
        description TEXT
    )
    """)
    
    cur.execute("""
    CREATE TABLE IF NOT EXISTS skill_assessments (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        skill_id INTEGER,
        question TEXT,
        op1 TEXT,
        op2 TEXT,
        op3 TEXT,
        op4 TEXT,
        answer TEXT,
        FOREIGN KEY (skill_id) REFERENCES skill_categories(id)
    )
    """)
    
    cur.execute("""
    CREATE TABLE IF NOT EXISTS student_skill_scores (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER,
        skill_id INTEGER,
        score FLOAT,
        level TEXT,
        FOREIGN KEY (student_id) REFERENCES students(id),
        FOREIGN KEY (skill_id) REFERENCES skill_categories(id)
    )
    """)
    
    cur.execute("""
    CREATE TABLE IF NOT EXISTS resumes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER,
        content TEXT,
        ats_score FLOAT,
        created_date TIMESTAMP,
        FOREIGN KEY (student_id) REFERENCES students(id)
    )
    """)
    
    cur.execute("""
    CREATE TABLE IF NOT EXISTS mock_interviews (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER,
        company_id INTEGER,
        interview_type TEXT,
        completed_date TIMESTAMP,
        FOREIGN KEY (student_id) REFERENCES students(id),
        FOREIGN KEY (company_id) REFERENCES companies(id)
    )
    """)
    
    # Add skill categories
    skills = [
        ("Data Structures & Algorithms", "Arrays, Linked Lists, Trees, Graphs, Sorting, Searching"),
        ("Object-Oriented Programming", "Classes, Inheritance, Polymorphism, Encapsulation, Design Patterns"),
        ("Python Programming", "Variables, Functions, Libraries, File Handling, OOP in Python"),
        ("Java Programming", "Classes, Interfaces, Collections, Exception Handling, Multithreading"),
        ("C++ Programming", "Pointers, Templates, STL, Memory Management, Competitive Programming"),
        ("Database Management", "SQL, Normalization, Indexing, Joins, Query Optimization"),
        ("Web Development", "HTML, CSS, JavaScript, Flask, Django, REST APIs"),
        ("Operating Systems", "Processes, Threads, Memory Management, File Systems, Scheduling"),
        ("Computer Networks", "OSI Model, TCP/IP, HTTP, DNS, Routing, Network Security"),
    ]
    
    for skill_name, description in skills:
        try:
            cur.execute("""
            INSERT INTO skill_categories(name, description)
            VALUES(?, ?)
            """, (skill_name, description))
        except sqlite3.IntegrityError:
            pass
    
    con.commit()
    con.close()


# ---------- LOGOUT ----------
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")


# ---------- RUN ----------
if __name__ == "__main__":
    init_db()
    init_skill_categories()
    app.run(debug=True)
