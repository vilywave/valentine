"""
V/ily.wave - Anonymous Valentine Confession Website
Admin Dashboard Version - Tanpa Float Menu & URL Admin Custom /login/admin
"""

from flask import Flask, render_template_string, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
import json
import os
import uuid
from datetime import datetime, date
from functools import wraps

app = Flask(__name__)
app.secret_key = "vily_wave_secret_2024"

USERS_FILE = "users.json"
MENFESS_FILE = "menfess.json"
REPORTS_FILE = "reports.json"

def load_json(filepath, default=None):
    if default is None:
        default = []
    if not os.path.exists(filepath):
        save_json(filepath, default)
        return default
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)

def save_json(filepath, data):
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def get_valentine_countdown():
    now = datetime.now()
    valentine = datetime(now.year, 2, 14, 0, 0, 0)
    if now > valentine:
        valentine = datetime(now.year + 1, 2, 14, 0, 0, 0)
    diff = valentine - now
    days = diff.days
    hours = diff.seconds // 3600
    minutes = (diff.seconds % 3600) // 60
    seconds = diff.seconds % 60
    return f"{days:02d} : {hours:02d} : {minutes:02d} : {seconds:02d}"

def ensure_admin():
    users = load_json(USERS_FILE)
    admin_exists = any(u.get("role") == "admin" for u in users)
    if not admin_exists:
        users.append({
            "id": str(uuid.uuid4()),
            "username": "vilywaveadm@gmail.com",
            "password": generate_password_hash("waveadm135"),
            "role": "admin",
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })
        save_json(USERS_FILE, users)

def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if "user_id" not in session or session.get("role") != "user":
            flash("Please login first", "warning")
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return decorated

def admin_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if "user_id" not in session or session.get("role") != "admin":
            flash("Admin access required", "danger")
            return redirect(url_for("admin_login"))
        return f(*args, **kwargs)
    return decorated

# ============================================================
# NEW DESIGN SYSTEM GLOBAL CSS (FLOAT MENU REMOVED)
# ============================================================
CSS = """
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    background: linear-gradient(120deg, #fff8f8 0%, #fceff4 45%, #f3e7ff 100%);
    font-family: 'Inter', sans-serif;
    color: #4c4c4c;
    overflow-x: hidden;
    line-height: 1.5;
}

.container {
    width: 92%;
    max-width: 1200px;
    margin: auto;
}

/* NAVBAR */
.navbar {
    margin-top: 24px;
    background: rgba(255, 255, 255, 0.55);
    backdrop-filter: blur(10px);
    border: 1px solid rgba(255, 255, 255, 0.7);
    border-radius: 28px;
    padding: 18px 32px;
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.logo {
    font-size: 2rem;
    font-weight: 700;
    letter-spacing: -1px;
    color: #2f2f2f;
    text-decoration: none;
}

.logo span {
    color: #f09bb7;
    font-family: 'Cormorant Garamond', serif;
    font-style: italic;
}

.nav-right {
    display: flex;
    align-items: center;
    gap: 18px;
}

.nav-links {
    display: flex;
    gap: 18px;
    align-items: center;
}

.nav-link, .nav-links a {
    font-size: .8rem;
    letter-spacing: 3px;
    color: #8b8b8b;
    text-transform: uppercase;
    text-decoration: none;
    transition: .3s;
}

.nav-links a:hover, .nav-links a.active {
    color: #f09bb7;
}

.login-btn, .logout-btn, .profile-btn {
    padding: 14px 30px;
    border-radius: 999px;
    border: none;
    background: #ffffff;
    color: #444;
    cursor: pointer;
    font-weight: 500;
    text-decoration: none;
    font-size: 0.85rem;
    box-shadow: 0 2px 8px rgba(0,0,0,0.05);
    transition: .3s;
    display: inline-block;
}

.login-btn:hover, .logout-btn:hover, .profile-btn:hover {
    transform: translateY(-2px);
    background: #f09bb7;
    color: #ffffff;
}

/* HERO */
.hero {
    min-height: 75vh;
    display: flex;
    justify-content: center;
    align-items: center;
    text-align: center;
    position: relative;
    padding: 60px 0;
}

.hero::before {
    content: "";
    position: absolute;
    width: 600px;
    height: 600px;
    background: radial-gradient(circle, #ffd5e7 0%, transparent 70%);
    top: 10%;
    left: 10%;
    opacity: .45;
    z-index: -1;
}

.hero::after {
    content: "";
    position: absolute;
    width: 600px;
    height: 600px;
    background: radial-gradient(circle, #e9d7ff 0%, transparent 70%);
    right: 0;
    bottom: 0;
    opacity: .5;
    z-index: -1;
}

.hero-small {
    font-size: .75rem;
    letter-spacing: 4px;
    text-transform: uppercase;
    color: #8d8d8d;
    margin-bottom: 24px;
}

.hero-title {
    font-family: 'Cormorant Garamond', serif;
    font-size: 7rem;
    line-height: .9;
    font-weight: 400;
    color: #343434;
}

.hero-title em {
    font-style: italic;
    font-weight: 300;
}

.hero-desc {
    max-width: 800px;
    margin: 40px auto;
    font-size: 1.4rem;
    color: #9a9a9a;
    line-height: 1.7;
}

.search-box {
    margin: auto;
    width: 500px;
    max-width: 90%;
    background: rgba(255, 255, 255, .55);
    border: 1px solid rgba(255, 255, 255, .8);
    backdrop-filter: blur(12px);
    border-radius: 999px;
    padding: 16px 28px;
    box-shadow: 0 4px 20px rgba(0,0,0,0.03);
}

.search-box input {
    width: 100%;
    border: none;
    background: transparent;
    outline: none;
    font-size: 1rem;
    color: #666;
    text-align: center;
}

.hero-buttons {
    margin-top: 28px;
    display: flex;
    justify-content: center;
    gap: 16px;
    flex-wrap: wrap;
}

.btn-primary {
    background: #f08db1;
    color: white;
    border: none;
    padding: 18px 34px;
    border-radius: 999px;
    font-weight: 600;
    letter-spacing: 1px;
    cursor: pointer;
    text-decoration: none;
    transition: .3s;
}

.btn-primary:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 20px rgba(240, 141, 177, 0.4);
}

.btn-secondary {
    background: rgba(255, 255, 255, .7);
    border: none;
    padding: 18px 34px;
    border-radius: 999px;
    font-weight: 500;
    color: #555;
    cursor: pointer;
    text-decoration: none;
    border: 1px solid rgba(255,255,255,0.8);
    transition: .3s;
}

.btn-secondary:hover {
    background: #ffffff;
    transform: translateY(-2px);
}

/* CARDS AND SECTIONS */
.section {
    min-height: 80vh;
    padding: 80px 0;
}

.section-header {
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    margin-bottom: 50px;
    flex-wrap: wrap;
    gap: 30px;
}

.live {
    font-size: .75rem;
    letter-spacing: 4px;
    text-transform: uppercase;
    color: #8d8d8d;
    margin-bottom: 14px;
}

.section-title {
    font-family: 'Cormorant Garamond', serif;
    font-size: 4rem;
    font-weight: 400;
    color: #2f2f2f;
}

.countdown {
    text-align: right;
}

.countdown p {
    font-size: .75rem;
    letter-spacing: 4px;
    text-transform: uppercase;
    color: #7d6e8f;
    margin-bottom: 14px;
}

.time {
    font-family: 'Cormorant Garamond', serif;
    font-size: 2rem;
    color: #3f3261;
    font-weight: 600;
    letter-spacing: 1px;
}

.cards {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
    gap: 28px;
}

.card {
    background: rgba(255, 255, 255, .45);
    border: 1px solid rgba(255, 255, 255, .7);
    backdrop-filter: blur(10px);
    border-radius: 34px;
    padding: 34px;
    min-height: 260px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    transition: .35s;
}

.card:hover {
    transform: translateY(-8px);
    background: rgba(255, 255, 255, 0.7);
    box-shadow: 0 10px 30px rgba(240, 141, 177, 0.08);
}

.card-top {
    font-size: .8rem;
    letter-spacing: 3px;
    color: #999;
    text-transform: uppercase;
    display: flex;
    justify-content: space-between;
}

.card-text {
    font-family: 'Cormorant Garamond', serif;
    font-size: 2rem;
    line-height: 1.4;
    color: #575757;
    margin: 24px 0;
}

.card-footer {
    text-align: right;
    color: #999;
    font-size: .9rem;
    display: flex;
    justify-content: space-between;
    align-items: center;
}

.report-link {
    font-size: 0.75rem;
    color: #ffb3c6;
    text-decoration: none;
    letter-spacing: 1px;
}
.report-link:hover {
    color: #ff4d6d;
}

/* FORM SYSTEM */
.form-box {
    max-width: 550px;
    margin: 40px auto;
    background: rgba(255, 255, 255, 0.5);
    border: 1px solid rgba(255,255,255,0.7);
    backdrop-filter: blur(10px);
    padding: 40px;
    border-radius: 34px;
    box-shadow: 0 10px 30px rgba(0,0,0,0.02);
}

.form-title {
    font-family: 'Cormorant Garamond', serif;
    font-size: 3rem;
    color: #2f2f2f;
    text-align: center;
    margin-bottom: 30px;
}

.form-title span {
    color: #f09bb7;
    font-style: italic;
}

.form-group {
    margin-bottom: 24px;
    text-align: left;
}

.form-label {
    font-size: .75rem;
    letter-spacing: 2px;
    color: #8d8d8d;
    display: block;
    margin-bottom: 10px;
    text-transform: uppercase;
}

.form-control {
    width: 100%;
    padding: 16px 20px;
    background: rgba(255,255,255,0.6);
    border: 1px solid rgba(255,255,255,0.8);
    border-radius: 16px;
    font-family: 'Inter', sans-serif;
    font-size: 0.95rem;
    color: #444;
    outline: none;
    transition: .3s;
}

.form-control:focus {
    background: #ffffff;
    border-color: #f09bb7;
    box-shadow: 0 4px 12px rgba(240,141,177,0.1);
}

textarea.form-control {
    min-height: 120px;
    resize: vertical;
}

.w-full {
    width: 100%;
}

/* DASHBOARD & GRID SYSTEM */
.dashboard-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 30px;
    margin-top: 40px;
}

.dashboard-column {
    background: rgba(255, 255, 255, 0.35);
    border: 1px solid rgba(255,255,255,0.6);
    border-radius: 34px;
    padding: 30px;
}

.column-title {
    font-size: .8rem;
    letter-spacing: 3px;
    color: #7d6e8f;
    text-transform: uppercase;
    margin-bottom: 20px;
    font-weight: 600;
    border-bottom: 1px solid rgba(255,255,255,0.5);
    padding-bottom: 10px;
}

.mini-card {
    background: rgba(255,255,255,0.5);
    padding: 20px;
    border-radius: 20px;
    margin-bottom: 16px;
    border: 1px solid rgba(255,255,255,0.6);
}

.mini-card-to {
    font-size: 0.75rem;
    letter-spacing: 1px;
    color: #999;
    font-weight: 600;
}

.mini-card-text {
    font-family: 'Cormorant Garamond', serif;
    font-size: 1.3rem;
    color: #444;
    margin: 8px 0;
}

/* NOTIFICATION FLASH SYSTEM */
.flash-container {
    position: fixed;
    top: 24px;
    right: 24px;
    z-index: 1000;
    max-width: 350px;
}

.flash {
    padding: 16px 24px;
    margin-bottom: 12px;
    border-radius: 20px;
    font-size: 0.85rem;
    background: rgba(255, 255, 255, 0.9);
    backdrop-filter: blur(8px);
    box-shadow: 0 10px 25px rgba(0,0,0,0.08);
    border-left: 4px solid #f09bb7;
    color: #444;
    cursor: pointer;
    transition: .3s;
}

.flash-success { border-left-color: #10b981; }
.flash-warning { border-left-color: #f59e0b; }
.flash-danger { border-left-color: #ef4444; }
.flash-info { border-left-color: #3b82f6; }

/* ADMIN SYSTEM CSS */
.admin-stats {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 20px;
    margin: 20px 0;
}
.stat-box {
    background: white;
    padding: 20px;
    border-radius: 16px;
    text-align: center;
    border: 1px solid #eee;
}
.stat-box h3 { font-size: 2rem; color: #f09bb7; margin-bottom: 5px; }
.stat-box p { font-size: 0.8rem; letter-spacing: 1px; color: #777; }

.admin-section-title {
    font-family: 'Cormorant Garamond', serif;
    font-size: 2.2rem;
    color: #333;
    margin: 40px 0 15px 0;
}

.admin-table {
    width: 100%;
    border-collapse: collapse;
    margin-top: 10px;
    background: white;
    border-radius: 16px;
    overflow: hidden;
    box-shadow: 0 4px 15px rgba(0,0,0,0.01);
}
.admin-table th, .admin-table td {
    padding: 14px 18px;
    text-align: left;
    border-bottom: 1px solid #f1f1f1;
    font-size: 0.85rem;
}
.admin-table th {
    background: #fcf8f9;
    color: #555;
    text-transform: uppercase;
    font-size: 0.75rem;
    letter-spacing: 1px;
}
.btn-admin {
    padding: 6px 14px;
    border-radius: 999px;
    font-size: 0.75rem;
    text-decoration: none;
    display: inline-block;
    font-weight: 500;
}
.btn-admin-danger { background: #fee2e2; color: #ef4444; }
.btn-admin-danger:hover { background: #ef4444; color: white; }
.btn-admin-muted { background: #f3f4f6; color: #6b7280; }
.btn-admin-muted:hover { background: #e5e7eb; }

/* RESPONSIVE MOBILE DEVICE */
@media(max-width:768px){
    .navbar { padding: 16px 20px; }
    .logo { font-size: 1.5rem; }
    .nav-links { display: none; }
    .hero-title { font-size: 3.8rem; }
    .hero-desc { font-size: 1.1rem; }
    .section-title { font-size: 2.8rem; }
    .countdown { text-align: left; }
    .card-text { font-size: 1.6rem; }
    .dashboard-grid { grid-template-columns: 1fr; }
    .admin-stats { grid-template-columns: 1fr; }
}
"""

# ============================================================
# LAYOUT HEADER RIGHT & NAV SYSTEM CACHING
# ============================================================
def get_header_right():
    if "user_id" in session and session.get("role") == "user":
        return f'<a href="/dashboard" class="profile-btn">PROFILE</a>'
    else:
        return '<a href="/login" class="login-btn">LOGIN</a>'

def get_nav_links(current_page):
    home_active = 'active' if current_page == 'home' else ''
    wave_active = 'active' if current_page == 'wave' else ''
    return f'''
    <div class="nav-links">
        <a href="/" class="{home_active}">HOME</a>
        <a href="/recent" class="{wave_active}">THE WAVE</a>
    </div>
    '''

# ============================================================
# HOME PAGE TEMPLATE
# ============================================================
HOME_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>V/ILY.WAVE — Soft Echoes of the Heart</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;0,600;1,300&family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    <style>""" + CSS + """</style>
</head>
<body>
    <div class="container">
        <nav class="navbar">
            <a href="/" class="logo">V/ILY.<span>WAVE</span></a>
            {{ nav_links|safe }}
            <div class="nav-right">
                {{ header_right|safe }}
            </div>
        </nav>
    </div>

    <section class="hero">
        <div class="hero-content">
            <div class="hero-small">EST. 2026 / DIGITAL CONFESSIONS</div>
            <h1 class="hero-title">
                Soft Echoes<br>
                <em>of the Heart.</em>
            </h1>
            <p class="hero-desc">
                A weightless space for anonymous whispers, romantic confessions, and hidden Valentine messages.
            </p>

            <div class="search-box">
                <form action="/search" method="GET">
                    <input type="text" name="q" placeholder="Search your name or handle...">
                </form>
            </div>

            <div class="hero-buttons">
                <a href="/send" class="btn-primary">SEND CONFESSION</a>
                <a href="/recent" class="btn-secondary">VIEW ALL</a>
            </div>
        </div>
    </section>

    {% with messages = get_flashed_messages(with_categories=true) %}
    {% if messages %}
    <div class="flash-container">
    {% for cat, msg in messages %}
        <div class="flash flash-{{cat}}" onclick="this.remove()">{{msg}}</div>
    {% endfor %}
    </div>
    {% endif %}
    {% endwith %}
</body>
</html>
"""

@app.route("/")
def index():
    header_right = get_header_right()
    nav_links = get_nav_links('home')
    return render_template_string(HOME_TEMPLATE, header_right=header_right, nav_links=nav_links)

# ============================================================
# RECENT WHISPERS TEMPLATE
# ============================================================
RECENT_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>The Wave — Recent Whispers</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;0,600;1,300&family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    <style>""" + CSS + """</style>
</head>
<body>
    <div class="container">
        <nav class="navbar">
            <a href="/" class="logo">V/ILY.<span>WAVE</span></a>
            {{ nav_links|safe }}
            <div class="nav-right">
                {{ header_right|safe }}
            </div>
        </nav>

        <section class="section">
            <div class="section-header">
                <div>
                    <div class="live">LIVE STREAM</div>
                    <h2 class="section-title">{{ title_label }}</h2>
                </div>
                <div class="countdown">
                    <p>VALENTINE'S DAY COUNTDOWN</p>
                    <div class="time" id="timer">{{ countdown }}</div>
                </div>
            </div>

            <div class="cards">
                {{ whispers|safe }}
            </div>
        </section>
    </div>

    <script>
    function updateCountdown() {
        const timerEl = document.getElementById("timer");
        if(!timerEl) return;
        
        const now = new Date();
        let year = now.getFullYear();
        let targetDate = new Date(`February 14, ${year} 00:00:00`).getTime();
        if (now.getTime() > targetDate) {
            targetDate = new Date(`February 14, ${year + 1} 00:00:00`).getTime();
        }

        const distance = targetDate - now.getTime();

        const days = Math.floor(distance / (1000 * 60 * 60 * 24));
        const hours = Math.floor((distance % (1000 * 60 * 60 * 24)) / (1000 * 60 * 60));
        const minutes = Math.floor((distance % (1000 * 60 * 60)) / (1000 * 60));
        const seconds = Math.floor((distance % (1000 * 60)) / 1000);

        const pad = (num) => String(num).padStart(2, '0');
        timerEl.innerHTML = `${pad(days)} : ${pad(hours)} : ${pad(minutes)} : ${pad(seconds)}`;
    }
    setInterval(updateCountdown, 1000);
    </script>

    {% with messages = get_flashed_messages(with_categories=true) %}
    {% if messages %}
    <div class="flash-container">
    {% for cat, msg in messages %}
        <div class="flash flash-{{cat}}" onclick="this.remove()">{{msg}}</div>
    {% endfor %}
    </div>
    {% endif %}
    {% endwith %}
</body>
</html>
"""

@app.route("/recent")
def recent():
    menfess = load_json(MENFESS_FILE)
    all_recent = sorted(menfess, key=lambda x: x["created_at"], reverse=True)
    countdown = get_valentine_countdown()
    header_right = get_header_right()
    nav_links = get_nav_links('wave')
    
    whispers = ""
    for m in all_recent[:20]:
        from_label = m.get("from_name") or "Anonymous"
        try:
            dt = datetime.strptime(m['created_at'][:10], "%Y-%m-%d")
            formatted_date = dt.strftime("%b %d, %Y")
        except:
            formatted_date = m['created_at'][:10]
            
        whispers += f"""
        <div class="card">
            <div class="card-top">
                <span>TO: {m['recipient'].upper()}</span>
                <a href="/report/{m['id']}" class="report-link">Report</a>
            </div>
            <div class="card-text">
                "{m['message']}"
            </div>
            <div class="card-footer">
                <span>— {from_label}</span>
                <small style="color:#ccc; font-size:0.75rem;">{formatted_date}</small>
            </div>
        </div>
        """
        
    if not whispers:
        whispers = '<div style="grid-column: 1/-1; text-align:center; padding:3rem; color:#888; font-family:\'Cormorant Garamond\', serif; font-size:2rem;">No whispers yet. Be the first to send one.</div>'
        
    return render_template_string(RECENT_TEMPLATE, whispers=whispers, countdown=countdown, header_right=header_right, nav_links=nav_links, title_label="Recent Whispers")

# ============================================================
# SEARCH SYSTEM LOGIC
# ============================================================
@app.route("/search")
def search():
    query = request.args.get("q", "").strip()
    menfess = load_json(MENFESS_FILE)
    countdown = get_valentine_countdown()
    header_right = get_header_right()
    nav_links = get_nav_links('')
    
    results = [m for m in menfess if query.lower() in m["recipient"].lower() or query.lower() in (m.get("from_name") or "").lower()]
    results = sorted(results, key=lambda x: x["created_at"], reverse=True)
    
    whispers = ""
    for m in results:
        from_label = m.get("from_name") or "Anonymous"
        try:
            dt = datetime.strptime(m['created_at'][:10], "%Y-%m-%d")
            formatted_date = dt.strftime("%b %d, %Y")
        except:
            formatted_date = m['created_at'][:10]
            
        whispers += f"""
        <div class="card">
            <div class="card-top">
                <span>TO: {m['recipient'].upper()}</span>
                <a href="/report/{m['id']}" class="report-link">Report</a>
            </div>
            <div class="card-text">
                "{m['message']}"
            </div>
            <div class="card-footer">
                <span>— {from_label}</span>
                <small style="color:#ccc; font-size:0.75rem;">{formatted_date}</small>
            </div>
        </div>
        """
        
    if not whispers:
        whispers = f'<div style="grid-column: 1/-1; text-align:center; padding:3rem; color:#888; font-family:\'Cormorant Garamond\', serif; font-size:2rem;">No whispers found for "{query}"</div>'
        
    return render_template_string(RECENT_TEMPLATE, whispers=whispers, countdown=countdown, header_right=header_right, nav_links=nav_links, title_label=f'Search: "{query}"')

# ============================================================
# UNIVERSAL FORM ROUTER & TEMPLATE
# ============================================================
FORM_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{{ form_title_raw }} — V/ILY.WAVE</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;0,600;1,300&family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    <style>""" + CSS + """</style>
</head>
<body>
    <div class="container">
        <nav class="navbar">
            <a href="/" class="logo">V/ILY.<span>WAVE</span></a>
            {{ nav_links|safe }}
            <div class="nav-right">
                {{ header_right|safe }}
            </div>
        </nav>

        <div class="form-box">
            <h1 class="form-title">{{ form_title_html|safe }}</h1>
            
            {% if note_html %}
                <div style="background: rgba(240,141,177,0.08); padding: 16px; border-radius: 16px; font-size: 0.8rem; color: #7d6e8f; margin-bottom: 24px; text-align: center; border: 1px dashed rgba(240,141,177,0.3)">
                    {{ note_html|safe }}
                </div>
            {% endif %}

            <form method="POST">
                {{ form_body|safe }}
            </form>
        </div>
    </div>

    {% with messages = get_flashed_messages(with_categories=true) %}
    {% if messages %}
    <div class="flash-container">
    {% for cat, msg in messages %}
        <div class="flash flash-{{cat}}" onclick="this.remove()">{{msg}}</div>
    {% endfor %}
    </div>
    {% endif %}
    {% endwith %}
</body>
</html>
"""

@app.route("/register", methods=["GET", "POST"])
def register():
    if "user_id" in session and session.get("role") == "user":
        return redirect(url_for("dashboard"))
        
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()
        confirm = request.form.get("confirm", "").strip()
        
        if not username or not password:
            flash("Please fill in all fields", "warning")
        elif len(username) < 3:
            flash("Username must be at least 3 characters", "warning")
        elif password != confirm:
            flash("Passwords do not match", "danger")
        else:
            users = load_json(USERS_FILE)
            if any(u["username"].lower() == username.lower() for u in users):
                flash("Username already taken", "warning")
            else:
                users.append({
                    "id": str(uuid.uuid4()),
                    "username": username,
                    "password": generate_password_hash(password),
                    "role": "user",
                    "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                })
                save_json(USERS_FILE, users)
                flash("Account created! Please login.", "success")
                return redirect(url_for("login"))

    body = '''
    <div class="form-group">
        <label class="form-label">Username</label>
        <input name="username" class="form-control" placeholder="Choose unique alias name" required>
    </div>
    <div class="form-group">
        <label class="form-label">Password</label>
        <input type="password" name="password" class="form-control" required>
    </div>
    <div class="form-group">
        <label class="form-label">Confirm Password</label>
        <input type="password" name="confirm" class="form-control" required>
    </div>
    <button type="submit" class="btn-primary w-full" style="border:none; cursor:pointer;">REGISTER</button>
    <div style="text-align:center; margin-top:20px; font-size:0.85rem;">
        <a href="/login" style="color:#8b8b8b; text-decoration:none;">Already have an account? <span style="color:#f09bb7;">Login</span></a>
    </div>
    '''
    return render_template_string(FORM_TEMPLATE, 
                                 form_title_raw="Register",
                                 form_title_html="Create <span>Account</span>",
                                 form_body=body,
                                 note_html=None,
                                 header_right=get_header_right(),
                                 nav_links=get_nav_links(''))

@app.route("/login", methods=["GET", "POST"])
def login():
    if "user_id" in session and session.get("role") == "user":
        return redirect(url_for("dashboard"))
        
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()
        
        users = load_json(USERS_FILE)
        user = next((u for u in users if u["username"].lower() == username.lower() and u["role"] == "user"), None)
        
        if user and check_password_hash(user["password"], password):
            session.clear()
            session["user_id"] = user["id"]
            session["username"] = user["username"]
            session["role"] = "user"
            flash(f"Welcome back, {user['username']}!", "success")
            return redirect(url_for("dashboard"))
        else:
            flash("Invalid username or password", "danger")

    body = '''
    <div class="form-group">
        <label class="form-label">Username</label>
        <input name="username" class="form-control" required>
    </div>
    <div class="form-group">
        <label class="form-label">Password</label>
        <input type="password" name="password" class="form-control" required>
    </div>
    <button type="submit" class="btn-primary w-full" style="border:none; cursor:pointer;">LOGIN</button>
    <div style="text-align:center; margin-top:20px; font-size:0.85rem;">
        <a href="/register" style="color:#8b8b8b; text-decoration:none;">Don't have an account? <span style="color:#f09bb7;">Register</span></a>
    </div>
    '''
    return render_template_string(FORM_TEMPLATE, 
                                 form_title_raw="Login",
                                 form_title_html="Welcome <span>Back</span>",
                                 form_body=body,
                                 note_html=None,
                                 header_right=get_header_right(),
                                 nav_links=get_nav_links(''))

@app.route("/send", methods=["GET", "POST"])
@login_required
def send_menfess():
    if request.method == "POST":
        recipient = request.form.get("recipient", "").strip()
        message = request.form.get("message", "").strip()
        from_name = request.form.get("from_name", "").strip()
        
        if not recipient or not message:
            flash("Recipient and message cannot be empty", "warning")
        else:
            menfess = load_json(MENFESS_FILE)
            menfess.append({
                "id": str(uuid.uuid4()),
                "sender": session["user_id"],
                "recipient": recipient,
                "message": message,
                "from_name": from_name if from_name else "Anonymous",
                "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            })
            save_json(MENFESS_FILE, menfess)
            flash("Your confession has been delivered softly!", "success")
            return redirect(url_for("recent"))

    body = '''
    <div class="form-group">
        <label class="form-label">To (Recipient's Name / Handle)</label>
        <input name="recipient" class="form-control" placeholder="e.g., Watanabe" required>
    </div>
    <div class="form-group">
        <label class="form-label">Your Hidden Message</label>
        <textarea name="message" class="form-control" placeholder="Write what's built up in your heart..." required></textarea>
    </div>
    <div class="form-group">
        <label class="form-label">From (Optional Alias)</label>
        <input name="from_name" class="form-control" placeholder="Leave empty for 'Anonymous'">
    </div>
    <button type="submit" class="btn-primary w-full" style="border:none; cursor:pointer;">SEND WHISPER</button>
    '''
    note = "Fully Protected Anonymous System: Your official account email/username is hidden. Only your optional custom alias will be rendered public."
    return render_template_string(FORM_TEMPLATE, 
                                 form_title_raw="Send Confession",
                                 form_title_html="Whisper a <span>Secret</span>",
                                 form_body=body,
                                 note_html=note,
                                 header_right=get_header_right(),
                                 nav_links=get_nav_links(''))

# ============================================================
# USER PROFILE DASHBOARD
# ============================================================
DASHBOARD_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Dashboard — V/ILY.WAVE</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;0,600;1,300&family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    <style>""" + CSS + """</style>
</head>
<body>
    <div class="container">
        <nav class="navbar">
            <a href="/" class="logo">V/ILY.<span>WAVE</span></a>
            {{ nav_links|safe }}
            <div class="nav-right">
                <a href="/logout" class="login-btn" style="background:#fee2e2; color:#ef4444;">LOGOUT</a>
            </div>
        </nav>

        <section class="section" style="min-height:auto; padding:40px 0 0 0;">
            <div style="text-align: left; background: rgba(255,255,255,0.4); padding: 30px; border-radius: 28px; border: 1px solid rgba(255,255,255,0.7);">
                <h2 style="font-family:'Cormorant Garamond', serif; font-size:3rem; color:#2f2f2f;">Hello, <span style="color:#f09bb7; font-style:italic;">{{ username }}</span></h2>
                <p style="color:#8d8d8d; font-size:0.9rem; margin-top:5px; letter-spacing:1px;">Your vault of digital valentine love letters.</p>
            </div>
        </section>

        <div class="dashboard-grid">
            <div class="dashboard-column">
                <div class="column-title">MESSAGES SENT</div>
                {{ sent_html|safe }}
                <div style="margin-top:20px;"><a href="/send" class="btn-primary" style="font-size:0.8rem; padding:12px 24px;">Send New</a></div>
            </div>

            <div class="dashboard-column">
                <div class="column-title">MESSAGES RECEIVED</div>
                {{ recv_html|safe }}
                <div style="margin-top:20px;"><a href="/search?q={{ username }}" class="btn-secondary" style="font-size:0.8rem; padding:12px 24px;">Search Public Index</a></div>
            </div>
        </div>
    </div>

    {% with messages = get_flashed_messages(with_categories=true) %}
    {% if messages %}
    <div class="flash-container">
    {% for cat, msg in messages %}
        <div class="flash flash-{{cat}}" onclick="this.remove()">{{msg}}</div>
    {% endfor %}
    </div>
    {% endif %}
    {% endwith %}
</body>
</html>
"""

@app.route("/dashboard")
@login_required
def dashboard():
    username = session["username"]
    menfess = load_json(MENFESS_FILE)
    nav_links = get_nav_links('')
    
    sent = [m for m in menfess if m["sender"] == session["user_id"]]
    received = [m for m in menfess if m["recipient"].lower() == username.lower()]
    
    sent_html = ""
    for m in sent[:10]:
        from_label = m.get("from_name") or "Anonymous"
        sent_html += f"""
        <div class="mini-card">
            <div class="mini-card-to">TO: {m['recipient'].upper()}</div>
            <div class="mini-card-text">"{m['message'][:80]}..."</div>
            <div style="font-size:0.7rem; color:#aaa;">Alias: {from_label} · {m['created_at'][:10]}</div>
        </div>
        """
        
    recv_html = ""
    for m in received[:10]:
        from_label = m.get("from_name") or "Anonymous"
        recv_html += f"""
        <div class="mini-card">
            <div class="mini-card-to">FROM: {from_label.upper()}</div>
            <div class="mini-card-text">"{m['message'][:80]}..."</div>
            <div style="font-size:0.7rem; color:#aaa;">Received · {m['created_at'][:10]}</div>
        </div>
        """
        
    if not sent_html:
        sent_html = '<div style="padding: 20px 0; color: #888; font-size:0.9rem;">You haven\'t sent any whispers yet.</div>'
    if not recv_html:
        recv_html = '<div style="padding: 20px 0; color: #888; font-size:0.9rem;">No papers tracked on your name. Share your name handle with friends.</div>'
        
    return render_template_string(DASHBOARD_TEMPLATE, username=username, sent_html=sent_html, recv_html=recv_html, nav_links=nav_links)

@app.route("/logout")
def logout():
    session.clear()
    flash("Logged out. Come back soon!", "info")
    return redirect(url_for("index"))

# ============================================================
# REPORT HANDLING LOGIC
# ============================================================
@app.route("/report/<mid>", methods=["GET", "POST"])
@login_required
def report_message(mid):
    menfess = load_json(MENFESS_FILE)
    msg = next((m for m in menfess if m["id"] == mid), None)
    if not msg:
        flash("Message not found", "danger")
        return redirect(url_for("recent"))
        
    if request.method == "POST":
        reason = request.form.get("reason", "").strip()
        if not reason:
            flash("Reason cannot be empty", "warning")
        else:
            reports = load_json(REPORTS_FILE)
            reports.append({
                "id": str(uuid.uuid4()),
                "message_id": mid,
                "reporter": session["user_id"],
                "reason": reason,
                "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            })
            save_json(REPORTS_FILE, reports)
            flash("Thank you. The report has been handed over to the moderator team.", "success")
            return redirect(url_for("recent"))

    body = f'''
    <div style="background:rgba(255,255,255,0.8); padding:16px; border-radius:12px; margin-bottom:20px; font-size:0.9rem;">
        <strong>Message Context:</strong><br>
        <span style="font-style:italic; color:#555;">"{msg['message']}"</span>
    </div>
    <div class="form-group">
        <label class="form-label">Reason for report</label>
        <input name="reason" class="form-control" placeholder="e.g., Harassment, Hate Speech, Spam" required>
    </div>
    <button type="submit" class="btn-primary w-full" style="border:none; cursor:pointer; background:#ef4444;">SUBMIT REPORT</button>
    '''
    return render_template_string(FORM_TEMPLATE,
                                 form_title_raw="Report Whisper",
                                 form_title_html="Report <span>Whisper</span>",
                                 form_body=body,
                                 note_html=None,
                                 header_right=get_header_right(),
                                 nav_links=get_nav_links(''))

# ============================================================
# CUSTOM MANUAL ADMIN DASHBOARD & GATEWAY SYSTEM
# ============================================================
ADMIN_LOGIN_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Admin Area — V/ILY.WAVE</title>
    <style>""" + CSS + """</style>
</head>
<body>
    <div class="container" style="max-width:450px; margin-top:100px;">
        <div class="form-box">
            <h1 class="form-title">Admin <span>Gate</span></h1>
            <form method="POST">
                <div class="form-group">
                    <label class="form-label">SYSTEM EMAIL</label>
                    <input name="username" class="form-control" required>
                </div>
                <div class="form-group">
                    <label class="form-label">PASS KEY</label>
                    <input type="password" name="password" class="form-control" required>
                </div>
                <button type="submit" class="btn-primary w-full" style="border:none;">VERIFY ACCESS</button>
            </form>
        </div>
    </div>
</body>
</html>
"""

@app.route("/login/admin", methods=["GET", "POST"])
def admin_login():
    ensure_admin()
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()
        
        users = load_json(USERS_FILE)
        admin = next((u for u in users if u["username"].lower() == username.lower() and u["role"] == "admin"), None)
        
        if admin and check_password_hash(admin["password"], password):
            session.clear()
            session["user_id"] = admin["id"]
            session["username"] = admin["username"]
            session["role"] = "admin"
            flash("Master systems online.", "success")
            return redirect(url_for("admin_dashboard"))
        else:
            flash("Invalid keys", "danger")
    return render_template_string(ADMIN_LOGIN_TEMPLATE)


ADMIN_DASHBOARD_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Control Center — Admin Dashboard</title>
    <style>""" + CSS + """</style>
</head>
<body>
    <div class="container" style="padding:40px 0;">
        <div class="navbar">
            <span class="logo">V/ILY.<span>HQ CONTROL</span></span>
            <a href="/logout" class="login-btn" style="background:#fee2e2; color:#ef4444;">SHUTDOWN</a>
        </div>
        
        <div class="admin-stats">
            <div class="stat-box">
                <h3>{{ total_users }}</h3>
                <p>TOTAL USERS</p>
            </div>
            <div class="stat-box">
                <h3>{{ total_menfess }}</h3>
                <p>TOTAL CONFESSIONS</p>
            </div>
            <div class="stat-box">
                <h3>{{ total_reports }}</h3>
                <p>PENDING REPORTS</p>
            </div>
        </div>

        <h2 class="admin-section-title">User Report Tickets</h2>
        <table class="admin-table">
            <thead>
                <tr>
                    <th>Target Confession</th>
                    <th>Reason Given</th>
                    <th>Reporter User</th>
                    <th>Date Tracked</th>
                    <th>Actions</th>
                </tr>
            </thead>
            <tbody>
                {{ report_rows|safe }}
            </tbody>
        </table>

        <h2 class="admin-section-title">Manage Confessions (Menfess)</h2>
        <table class="admin-table">
            <thead>
                <tr>
                    <th>From</th>
                    <th>To (Recipient)</th>
                    <th>Message Snippet</th>
                    <th>Timestamp</th>
                    <th>Actions</th>
                </tr>
            </thead>
            <tbody>
                {{ menfess_rows|safe }}
            </tbody>
        </table>

        <h2 class="admin-section-title">Manage Registered Users</h2>
        <table class="admin-table">
            <thead>
                <tr>
                    <th>Username Alias</th>
                    <th>User ID</th>
                    <th>Joined At</th>
                    <th>Actions</th>
                </tr>
            </thead>
            <tbody>
                {{ user_rows|safe }}
            </tbody>
        </table>
    </div>
    
    {% with messages = get_flashed_messages(with_categories=true) %}
    {% if messages %}
    <div class="flash-container">
    {% for cat, msg in messages %}
        <div class="flash flash-{{cat}}" onclick="this.remove()">{{msg}}</div>
    {% endfor %}
    </div>
    {% endif %}
    {% endwith %}
</body>
</html>
"""

@app.route("/admin/dashboard")
@admin_required
def admin_dashboard():
    reports = load_json(REPORTS_FILE)
    menfess = load_json(MENFESS_FILE)
    users = load_json(USERS_FILE)
    
    # Filter non-admin users
    regular_users = [u for u in users if u.get("role") != "admin"]
    
    # Render Reports Rows
    report_rows = ""
    for r in sorted(reports, key=lambda x: x["created_at"], reverse=True):
        msg = next((m for m in menfess if m["id"] == r["message_id"]), None)
        reporter = next((u for u in users if u["id"] == r.get("reporter", "")), None)
        msg_preview = f"To: {msg['recipient']} | \"{msg['message'][:30]}...\"" if msg else "[Already Deleted]"
        reporter_name = f"@{reporter['username']}" if reporter else "Guest Log"
        
        report_rows += f"""
        <tr>
            <td>{msg_preview}</td>
            <td><strong>{r['reason']}</strong></td>
            <td>{reporter_name}</td>
            <td>{r['created_at'][:16]}</td>
            <td>
                <a href="/admin/menfess/delete/{r['message_id']}?ref=dash" class="btn-admin btn-admin-danger">Delete Content</a>
                <a href="/admin/reports/ignore/{r['id']}" class="btn-admin btn-admin-muted">Ignore</a>
            </td>
        </tr>
        """
    if not report_rows:
        report_rows = '<tr><td colspan="5" style="text-align:center; padding:20px; color:#aaa;">System clean. No reports submitted.</td></tr>'

    # Render Menfess Rows
    menfess_rows = ""
    for m in sorted(menfess, key=lambda x: x["created_at"], reverse=True):
        menfess_rows += f"""
        <tr>
            <td>{m.get('from_name') or 'Anonymous'}</td>
            <td><strong>{m['recipient']}</strong></td>
            <td>"{m['message'][:40]}..."</td>
            <td>{m['created_at'][:16]}</td>
            <td>
                <a href="/admin/menfess/delete/{m['id']}?ref=dash" class="btn-admin btn-admin-danger">Delete</a>
            </td>
        </tr>
        """
    if not menfess_rows:
        menfess_rows = '<tr><td colspan="5" style="text-align:center; padding:20px; color:#aaa;">No confessions inside the registry.</td></tr>'

    # Render User Rows
    user_rows = ""
    for u in sorted(regular_users, key=lambda x: x.get("created_at", ""), reverse=True):
        user_rows += f"""
        <tr>
            <td><strong>@{u['username']}</strong></td>
            <td style="color:#aaa; font-size:0.75rem;">{u['id']}</td>
            <td>{u.get('created_at', 'N/A')[:10]}</td>
            <td>
                <a href="/admin/user/delete/{u['id']}" class="btn-admin btn-admin-danger" onclick="return confirm('Delete this user account? All logs remain inside registry.')">Ban User</a>
            </td>
        </tr>
        """
    if not user_rows:
        user_rows = '<tr><td colspan="4" style="text-align:center; padding:20px; color:#aaa;">No registered standard accounts.</td></tr>'

    return render_template_string(
        ADMIN_DASHBOARD_TEMPLATE,
        total_users=len(regular_users),
        total_menfess=len(menfess),
        total_reports=len(reports),
        report_rows=report_rows,
        menfess_rows=menfess_rows,
        user_rows=user_rows
    )

@app.route("/admin/reports/ignore/<rid>")
@admin_required
def admin_ignore_report(rid):
    reports = load_json(REPORTS_FILE)
    reports = [r for r in reports if r["id"] != rid]
    save_json(REPORTS_FILE, reports)
    flash("Report ticket cleared from logs", "info")
    return redirect(url_for("admin_dashboard"))

@app.route("/admin/menfess/delete/<mid>")
@admin_required
def admin_delete_menfess(mid):
    menfess = load_json(MENFESS_FILE)
    menfess = [m for m in menfess if m["id"] != mid]
    save_json(MENFESS_FILE, menfess)
    
    reports = load_json(REPORTS_FILE)
    reports = [r for r in reports if r["message_id"] != mid]
    save_json(REPORTS_FILE, reports)
    
    flash("Confession content completely wiped from system logs", "success")
    return redirect(url_for("admin_dashboard"))

@app.route("/admin/user/delete/<uid>")
@admin_required
def admin_delete_user(uid):
    users = load_json(USERS_FILE)
    users = [u for u in users if u["id"] != uid]
    save_json(USERS_FILE, users)
    
    flash("User account successfully dropped from server database", "success")
    return redirect(url_for("admin_dashboard"))

# ============================================================
# APP INITIATOR RUNNER
# ============================================================
if __name__ == "__main__":
    ensure_admin()
    app.run(debug=True)