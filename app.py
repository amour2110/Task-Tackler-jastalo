import streamlit as st
import datetime
import time
import random
from typing import Dict, List, Tuple

# Page configuration
st.set_page_config(
    page_title="Task Tackler",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS to match the original design
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Segoe+UI:wght@300;400;600;700&display=swap');
    
    /* Reset and base styles */
    .main .block-container {
        padding: 0;
        max-width: 100%;
    }
    
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        min-height: 100vh;
    }
    
    /* Hide default Streamlit elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .stDeployButton {display: none;}
    
    /* Custom container for the app */
    .app-container {
        display: flex;
        min-height: 100vh;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    
    /* Sidebar styles */
    .sidebar-container {
        width: 280px;
        background: white;
        padding: 25px 20px;
        box-shadow: 0 0 25px rgba(0,0,0,0.1);
        display: flex;
        flex-direction: column;
    }
    
    .logo-section {
        display: flex;
        align-items: center;
        gap: 15px;
        margin-bottom: 40px;
        padding: 0 10px;
    }
    
    .logo {
        width: 40px;
        height: 40px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 10px;
        display: flex;
        align-items: center;
        justify-content: center;
        color: white;
        font-weight: bold;
        font-size: 18px;
    }
    
    .app-title {
        font-size: 24px;
        font-weight: 700;
        color: #333;
        margin: 0;
    }
    
    .streak-card {
        background: linear-gradient(135deg, #ff6b6b 0%, #ee5a24 100%);
        color: white;
        padding: 20px;
        border-radius: 15px;
        text-align: center;
        margin-bottom: 30px;
    }
    
    .streak-label {
        font-size: 14px;
        opacity: 0.9;
        margin-bottom: 5px;
    }
    
    .streak-count {
        font-size: 32px;
        font-weight: 700;
        margin-bottom: 10px;
    }
    
    .streak-fire {
        font-size: 24px;
    }
    
    .nav-section {
        flex: 1;
    }
    
    .nav-title {
        font-size: 12px;
        color: #6c757d;
        text-transform: uppercase;
        font-weight: 600;
        margin-bottom: 15px;
        padding: 0 10px;
    }
    
    .nav-item {
        display: flex;
        align-items: center;
        gap: 15px;
        padding: 15px 20px;
        margin-bottom: 5px;
        border-radius: 12px;
        cursor: pointer;
        transition: all 0.3s ease;
        text-decoration: none;
        color: #333;
        background: transparent;
        border: none;
        width: 100%;
        text-align: left;
    }
    
    .nav-item:hover {
        background: #f8f9fa;
    }
    
    .nav-item.active {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4);
    }
    
    .nav-icon {
        font-size: 20px;
        width: 24px;
        text-align: center;
    }
    
    .nav-text {
        font-weight: 600;
        font-size: 16px;
    }
    
    /* Main content styles */
    .main-content {
        flex: 1;
        padding: 25px;
        overflow-y: auto;
    }
    
    .header {
        background: white;
        padding: 15px 30px;
        border-radius: 15px;
        box-shadow: 0 8px 25px rgba(0,0,0,0.1);
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 25px;
    }
    
    .page-title {
        font-size: 28px;
        font-weight: 700;
        color: #333;
        margin: 0;
    }
    
    .user-profile {
        position: relative;
    }
    
    .profile-trigger {
        display: flex;
        align-items: center;
        gap: 10px;
        padding: 8px 15px;
        background: #f8f9fa;
        border-radius: 25px;
        cursor: pointer;
        transition: all 0.3s ease;
    }
    
    .profile-trigger:hover {
        background: #e9ecef;
    }
    
    .user-avatar {
        width: 35px;
        height: 35px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        color: white;
        font-weight: bold;
        font-size: 14px;
    }
    
    .user-name {
        font-weight: 600;
        color: #333;
    }
    
    /* Content sections */
    .content-section {
        display: none;
    }
    
    .content-section.active {
        display: block;
    }
    
    /* Dashboard Grid Layout */
    .dashboard-grid {
        display: grid;
        grid-template-columns: 2fr 1fr;
        gap: 25px;
    }
    
    .left-column, .right-column {
        display: flex;
        flex-direction: column;
        gap: 25px;
    }
    
    /* Card Styles */
    .card {
        background: white;
        border-radius: 15px;
        padding: 25px;
        box-shadow: 0 8px 25px rgba(0,0,0,0.1);
    }
    
    .card-title {
        font-size: 20px;
        font-weight: 600;
        color: #333;
        margin-bottom: 20px;
        padding-bottom: 10px;
        border-bottom: 2px solid #f8f9fa;
        display: flex;
        align-items: center;
        gap: 10px;
    }
    
    /* Upcoming Deadlines */
    .deadline-item {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 15px 0;
        border-bottom: 1px solid #e9ecef;
    }
    
    .deadline-item:last-child {
        border-bottom: none;
    }
    
    .deadline-info {
        display: flex;
        flex-direction: column;
        gap: 5px;
    }
    
    .deadline-subject {
        font-weight: 600;
        color: #333;
    }
    
    .deadline-date {
        font-size: 14px;
        color: #6c757d;
    }
    
    .deadline-badge {
        background: #ff6b6b;
        color: white;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 600;
    }
    
    /* Study History Table */
    .study-table {
        width: 100%;
        border-collapse: collapse;
    }
    
    .study-table th, .study-table td {
        padding: 12px 15px;
        text-align: left;
        border-bottom: 1px solid #e9ecef;
    }
    
    .study-table th {
        background: #f8f9fa;
        font-weight: 600;
        color: #495057;
    }
    
    .study-table tr:hover {
        background: #f8f9fa;
    }
    
    .hours-badge {
        background: #667eea;
        color: white;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 600;
    }
    
    /* Weekly Study Hours */
    .week-grid {
        display: grid;
        grid-template-columns: repeat(7, 1fr);
        gap: 10px;
        margin-top: 15px;
    }
    
    .day-cell {
        background: #f8f9fa;
        padding: 15px 10px;
        border-radius: 10px;
        text-align: center;
        transition: all 0.3s ease;
    }
    
    .day-cell:hover {
        background: #667eea;
        color: white;
    }
    
    .day-cell:hover .day-label,
    .day-cell:hover .hours {
        color: white;
    }
    
    .day-label {
        font-size: 12px;
        color: #6c757d;
        margin-bottom: 5px;
    }
    
    .hours {
        font-size: 16px;
        font-weight: 600;
        color: #333;
    }
    
    /* AI Smart Calendar */
    .calendar-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 15px;
    }
    
    .calendar-month {
        font-weight: 600;
        color: #333;
        font-size: 18px;
    }
    
    .calendar-nav {
        display: flex;
        gap: 10px;
    }
    
    .calendar-nav button {
        background: #f8f9fa;
        border: none;
        padding: 8px 12px;
        border-radius: 8px;
        cursor: pointer;
        transition: all 0.3s ease;
        font-weight: bold;
    }
    
    .calendar-nav button:hover {
        background: #667eea;
        color: white;
    }
    
    .calendar-grid {
        display: grid;
        grid-template-columns: repeat(7, 1fr);
        gap: 8px;
        margin-bottom: 20px;
    }
    
    .calendar-day {
        padding: 15px 5px;
        text-align: center;
        border-radius: 8px;
        font-size: 14px;
        transition: all 0.3s ease;
        min-height: 60px;
        display: flex;
        align-items: center;
        justify-content: center;
        flex-direction: column;
    }
    
    .calendar-day.header {
        font-weight: 600;
        background: #f8f9fa;
        font-size: 12px;
        color: #6c757d;
        min-height: auto;
        padding: 10px 5px;
    }
    
    .calendar-day.today {
        background: #667eea;
        color: white;
        font-weight: bold;
    }
    
    .calendar-day.other-month {
        color: #ccc;
    }
    
    .calendar-day:not(.header):not(.other-month):hover {
        background: #e9ecef;
        cursor: pointer;
    }
    
    .today-schedule {
        margin-top: 20px;
    }
    
    .schedule-item {
        display: flex;
        align-items: center;
        gap: 15px;
        padding: 12px 0;
        border-bottom: 1px solid #e9ecef;
    }
    
    .schedule-item:last-child {
        border-bottom: none;
    }
    
    .schedule-time {
        font-weight: 600;
        color: #333;
        min-width: 80px;
        font-size: 14px;
    }
    
    .schedule-task {
        color: #495057;
        font-size: 14px;
    }
    
    /* Focus Timer */
    .timer-container {
        text-align: center;
        padding: 40px 0;
    }
    
    .timer-display {
        font-size: 72px;
        font-weight: 700;
        color: #333;
        margin: 30px 0;
        font-family: 'Courier New', monospace;
    }
    
    .timer-motto {
        font-size: 18px;
        color: #6c757d;
        margin-bottom: 30px;
        font-style: italic;
    }
    
    .timer-controls {
        display: flex;
        gap: 15px;
        justify-content: center;
    }
    
    .timer-btn {
        padding: 15px 30px;
        border: none;
        border-radius: 25px;
        font-weight: 600;
        cursor: pointer;
        transition: all 0.3s ease;
        font-size: 16px;
        min-width: 120px;
    }
    
    .timer-btn.start {
        background: #51cf66;
        color: white;
    }
    
    .timer-btn.pause {
        background: #ffd43b;
        color: white;
    }
    
    .timer-btn.reset {
        background: #ff6b6b;
        color: white;
    }
    
    .timer-btn:hover {
        transform: translateY(-3px);
        box-shadow: 0 8px 20px rgba(0,0,0,0.2);
    }
    
    /* Motivation Zone */
    .motivation-content {
        text-align: center;
    }
    
    .daily-quote {
        background: #f8f9fa;
        padding: 30px;
        border-radius: 15px;
        margin-bottom: 30px;
        border-left: 5px solid #667eea;
    }
    
    .quote-text {
        font-size: 20px;
        font-style: italic;
        color: #495057;
        line-height: 1.6;
        margin-bottom: 15px;
    }
    
    .streak-motivation {
        background: linear-gradient(135deg, #ff6b6b 0%, #ee5a24 100%);
        color: white;
        padding: 25px;
        border-radius: 15px;
        margin-bottom: 30px;
    }
    
    .streak-motivation-text {
        font-size: 24px;
        font-weight: 700;
        margin-bottom: 10px;
    }
    
    .stats-grid {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 20px;
        margin-top: 20px;
    }
    
    .stat-card {
        background: #f8f9fa;
        padding: 25px;
        border-radius: 15px;
        text-align: center;
        transition: all 0.3s ease;
    }
    
    .stat-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 25px rgba(0,0,0,0.1);
    }
    
    .stat-value {
        font-size: 32px;
        font-weight: 700;
        color: #667eea;
        margin-bottom: 10px;
    }
    
    .stat-label {
        font-size: 14px;
        color: #6c757d;
        font-weight: 600;
    }
    
    /* Responsive Design */
    @media (max-width: 1024px) {
        .dashboard-grid {
            grid-template-columns: 1fr;
        }
    }
    
    @media (max-width: 768px) {
        .app-container {
            flex-direction: column;
        }
        
        .sidebar-container {
            width: 100%;
            position: fixed;
            top: 0;
            left: 0;
            height: 100vh;
            transform: translateX(-100%);
            transition: transform 0.3s ease;
            z-index: 999;
        }
        
        .sidebar-container.mobile-open {
            transform: translateX(0);
        }
        
        .main-content {
            padding: 15px;
            margin-top: 60px;
            padding-bottom: 70px;
        }
        
        .header {
            display: none;
        }
        
        .card {
            padding: 20px;
        }
        
        .timer-display {
            font-size: 48px;
        }
        
        .timer-controls {
            flex-direction: column;
            align-items: center;
        }
        
        .timer-btn {
            width: 100%;
            max-width: 200px;
        }
        
        .week-grid {
            grid-template-columns: repeat(4, 1fr);
        }
        
        .calendar-day {
            padding: 10px 3px;
            min-height: 50px;
            font-size: 12px;
        }
    }
    
    @media (max-width: 480px) {
        .main-content {
            padding: 10px;
            margin-top: 60px;
            padding-bottom: 70px;
        }
        
        .week-grid {
            grid-template-columns: repeat(2, 1fr);
        }
        
        .stats-grid {
            grid-template-columns: 1fr;
        }
        
        .timer-display {
            font-size: 36px;
        }
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'current_section' not in st.session_state:
    st.session_state.current_section = 'dashboard'

if 'timer_running' not in st.session_state:
    st.session_state.timer_running = False

if 'timer_time' not in st.session_state:
    st.session_state.timer_time = 25 * 60  # 25 minutes in seconds

if 'current_date' not in st.session_state:
    st.session_state.current_date = datetime.datetime.now()

# Sample data
deadlines = [
    {"subject": "System Fundamentals", "date": "Oct 5, 2025", "badge": "Tomorrow"},
    {"subject": "Application Devt.", "date": "Oct 6, 2025", "badge": "2 days"},
    {"subject": "Rizal", "date": "Oct 4, 2025", "badge": "Today"}
]

study_history = [
    {"date": "Sept 29", "subject": "System Fundamentals", "hours": "4h"},
    {"date": "Oct 2", "subject": "Application Devt.", "hours": "7h"},
    {"date": "Oct 1", "subject": "Rizal", "hours": "2h"}
]

weekly_hours = [
    {"day": "Mon", "hours": "4h"},
    {"day": "Tue", "hours": "5h"},
    {"day": "Wed", "hours": "6h"},
    {"day": "Thu", "hours": "7h"},
    {"day": "Fri", "hours": "8h"},
    {"day": "Sat", "hours": "9h"},
    {"day": "Sun", "hours": "10h"}
]

today_schedule = [
    {"time": "10:00 AM", "task": "System Fundamentals"},
    {"time": "01:00 PM", "task": "Application Making"},
    {"time": "07:00 PM", "task": "Rizal History"},
    {"time": "09:00 PM", "task": "Review & Planning"}
]

motivational_quotes = [
    "Believe in yourself! You are capable of amazing things when you put your mind to it. Every small step forward is progress worth celebrating.",
    "Success is not final, failure is not fatal: it is the courage to continue that counts.",
    "The only way to do great work is to love what you do.",
    "Don't watch the clock; do what it does. Keep going.",
    "The future belongs to those who believe in the beauty of their dreams."
]

def generate_calendar(year, month):
    """Generate calendar HTML for the given month and year"""
    first_day = datetime.date(year, month, 1).weekday()
    days_in_month = (datetime.date(year, month + 1, 1) - datetime.date(year, month, 1)).days
    today = datetime.date.today()
    
    # Day headers
    days = ['S', 'M', 'T', 'W', 'T', 'F', 'S']
    calendar_html = '<div class="calendar-grid">'
    
    # Add day headers
    for day in days:
        calendar_html += f'<div class="calendar-day header">{day}</div>'
    
    # Add empty cells for days before first day of month
    for i in range(first_day):
        prev_month_days = (datetime.date(year, month, 1) - datetime.timedelta(days=1)).day
        day_num = prev_month_days - first_day + i + 1
        calendar_html += f'<div class="calendar-day other-month">{day_num}</div>'
    
    # Add days of the month
    for day in range(1, days_in_month + 1):
        is_today = (year == today.year and month == today.month and day == today.day)
        today_class = "today" if is_today else ""
        calendar_html += f'<div class="calendar-day {today_class}">{day}</div>'
    
    # Fill remaining cells with next month days
    total_cells = 42  # 6 rows x 7 days
    remaining_cells = total_cells - (first_day + days_in_month)
    for i in range(1, remaining_cells + 1):
        calendar_html += f'<div class="calendar-day other-month">{i}</div>'
    
    calendar_html += '</div>'
    return calendar_html

def format_timer_time(seconds):
    """Format timer time as MM:SS"""
    minutes = seconds // 60
    seconds = seconds % 60
    return f"{minutes:02d}:{seconds:02d}"

def sidebar():
    """Create the sidebar navigation"""
    with st.sidebar:
        st.markdown("""
        <div class="sidebar-container">
            <div class="logo-section">
                <div class="logo">TT</div>
                <h1 class="app-title">Task Tackler</h1>
            </div>
            
            <div class="streak-card">
                <div class="streak-label">Current Streak</div>
                <div class="streak-count">3 Days</div>
                <div class="streak-fire">🔥</div>
            </div>
            
            <div class="nav-section">
                <div class="nav-title">Main Menu</div>
        """, unsafe_allow_html=True)
        
        # Navigation buttons
        if st.button("📊 Dashboard", key="nav_dashboard", use_container_width=True):
            st.session_state.current_section = 'dashboard'
            st.rerun()
        
        if st.button("📅 AI Smart Calendar", key="nav_calendar", use_container_width=True):
            st.session_state.current_section = 'calendar'
            st.rerun()
        
        if st.button("⏱️ Focus Timer", key="nav_timer", use_container_width=True):
            st.session_state.current_section = 'timer'
            st.rerun()
        
        if st.button("💪 Motivation Zone", key="nav_motivation", use_container_width=True):
            st.session_state.current_section = 'motivation'
            st.rerun()
        
        st.markdown("</div></div>", unsafe_allow_html=True)

def dashboard_section():
    """Create the dashboard section"""
    st.markdown("""
    <div class="header">
        <h1 class="page-title">Dashboard</h1>
        <div class="user-profile">
            <div class="profile-trigger">
                <div class="user-avatar">JS</div>
                <span class="user-name">Jastine Mae Siega</span>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Upcoming Deadlines
        st.markdown("""
        <div class="card">
            <h2 class="card-title">📅 Upcoming Deadlines</h2>
        """, unsafe_allow_html=True)
        
        for deadline in deadlines:
            st.markdown(f"""
            <div class="deadline-item">
                <div class="deadline-info">
                    <div class="deadline-subject">{deadline['subject']}</div>
                    <div class="deadline-date">Due: {deadline['date']}</div>
                </div>
                <span class="deadline-badge">{deadline['badge']}</span>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("</div>", unsafe_allow_html=True)
        
        # Study History
        st.markdown("""
        <div class="card">
            <h2 class="card-title">📚 Study History</h2>
            <table class="study-table">
                <thead>
                    <tr>
                        <th>Date</th>
                        <th>Subject</th>
                        <th>Hours</th>
                    </tr>
                </thead>
                <tbody>
        """, unsafe_allow_html=True)
        
        for study in study_history:
            st.markdown(f"""
            <tr>
                <td>{study['date']}</td>
                <td>{study['subject']}</td>
                <td><span class="hours-badge">{study['hours']}</span></td>
            </tr>
            """, unsafe_allow_html=True)
        
        st.markdown("</tbody></table></div>", unsafe_allow_html=True)
    
    with col2:
        # Weekly Study Hours
        st.markdown("""
        <div class="card">
            <h2 class="card-title">📊 Weekly Study Hours</h2>
            <div class="week-grid">
        """, unsafe_allow_html=True)
        
        for day in weekly_hours:
            st.markdown(f"""
            <div class="day-cell">
                <div class="day-label">{day['day']}</div>
                <div class="hours">{day['hours']}</div>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("</div></div>", unsafe_allow_html=True)
        
        # AI Smart Calendar (Dashboard version)
        st.markdown("""
        <div class="card">
            <h2 class="card-title">🤖 AI Smart Calendar</h2>
            <div class="calendar-header">
                <div class="calendar-month">October 2025</div>
                <div class="calendar-nav">
                    <button onclick="changeMonth(-1)">‹</button>
                    <button onclick="changeMonth(1)">›</button>
                </div>
            </div>
        """, unsafe_allow_html=True)
        
        calendar_html = generate_calendar(2025, 10)
        st.markdown(calendar_html, unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

def calendar_section():
    """Create the AI Smart Calendar section"""
    st.markdown("""
    <div class="header">
        <h1 class="page-title">AI Smart Calendar</h1>
        <div class="user-profile">
            <div class="profile-trigger">
                <div class="user-avatar">JS</div>
                <span class="user-name">Jastine Mae Siega</span>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Main Calendar
        st.markdown("""
        <div class="card">
            <h2 class="card-title">📅 AI Smart Calendar</h2>
            <div class="calendar-header">
                <div class="calendar-month">October 2025</div>
                <div class="calendar-nav">
                    <button onclick="changeMonth(-1)">‹</button>
                    <button onclick="changeMonth(1)">›</button>
                </div>
            </div>
        """, unsafe_allow_html=True)
        
        calendar_html = generate_calendar(2025, 10)
        st.markdown(calendar_html, unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col2:
        # Today's Schedule
        st.markdown("""
        <div class="card">
            <h2 class="card-title">📋 Today's Schedule</h2>
            <div class="today-schedule">
        """, unsafe_allow_html=True)
        
        for schedule in today_schedule:
            st.markdown(f"""
            <div class="schedule-item">
                <div class="schedule-time">{schedule['time']}</div>
                <div class="schedule-task">{schedule['task']}</div>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("</div></div>", unsafe_allow_html=True)

def timer_section():
    """Create the Focus Timer section"""
    st.markdown("""
    <div class="header">
        <h1 class="page-title">Focus Timer</h1>
        <div class="user-profile">
            <div class="profile-trigger">
                <div class="user-avatar">JS</div>
                <span class="user-name">Jastine Mae Siega</span>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="card">
        <div class="timer-container">
            <h2 class="card-title">⏱️ Focus Timer</h2>
            <div class="timer-motto">Focus now, succeed later!</div>
            <div class="timer-display" id="timerDisplay">{}</div>
            <div class="timer-controls">
                <button class="timer-btn start" onclick="startTimer()">Start</button>
                <button class="timer-btn pause" onclick="pauseTimer()">Pause</button>
                <button class="timer-btn reset" onclick="resetTimer()">Reset</button>
            </div>
        </div>
    </div>
    """.format(format_timer_time(st.session_state.timer_time)), unsafe_allow_html=True)
    
    # Timer controls
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("Start", key="timer_start", use_container_width=True):
            st.session_state.timer_running = True
            st.rerun()
    
    with col2:
        if st.button("Pause", key="timer_pause", use_container_width=True):
            st.session_state.timer_running = False
            st.rerun()
    
    with col3:
        if st.button("Reset", key="timer_reset", use_container_width=True):
            st.session_state.timer_running = False
            st.session_state.timer_time = 25 * 60
            st.rerun()
    
    # Auto-update timer if running
    if st.session_state.timer_running:
        if st.session_state.timer_time > 0:
            time.sleep(1)
            st.session_state.timer_time -= 1
            st.rerun()
        else:
            st.session_state.timer_running = False
            st.success("Focus session completed! 🎉")
            st.rerun()

def motivation_section():
    """Create the Motivation Zone section"""
    st.markdown("""
    <div class="header">
        <h1 class="page-title">Motivation Zone</h1>
        <div class="user-profile">
            <div class="profile-trigger">
                <div class="user-avatar">JS</div>
                <span class="user-name">Jastine Mae Siega</span>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="card">
        <div class="motivation-content">
            <h2 class="card-title">💪 Motivation Zone</h2>
            
            <div class="daily-quote">
                <div class="quote-text">
                    "{}"
                </div>
                <div style="font-weight: 600; color: #667eea;">Daily Quote of the Day</div>
            </div>

            <div class="streak-motivation">
                <div class="streak-motivation-text">Day 3 Streak - Keep going! 🔥</div>
                <div>You're building amazing habits!</div>
            </div>

            <div class="stats-grid">
                <div class="stat-card">
                    <div class="stat-value">2</div>
                    <div class="stat-label">Tasks Completed</div>
                </div>
                <div class="stat-card">
                    <div class="stat-value">9</div>
                    <div class="stat-label">Total Study Time</div>
                </div>
                <div class="stat-card">
                    <div class="stat-value">87%</div>
                    <div class="stat-label">Focus Rate</div>
                </div>
                <div class="stat-card">
                    <div class="stat-value">12</div>
                    <div class="stat-label">Goals Achieved</div>
                </div>
            </div>
        </div>
    </div>
    """.format(random.choice(motivational_quotes)), unsafe_allow_html=True)

def main():
    """Main application function"""
    st.markdown('<div class="app-container">', unsafe_allow_html=True)
    
    # Sidebar
    sidebar()
    
    # Main content
    st.markdown('<div class="main-content">', unsafe_allow_html=True)
    
    # Show current section
    if st.session_state.current_section == 'dashboard':
        dashboard_section()
    elif st.session_state.current_section == 'calendar':
        calendar_section()
    elif st.session_state.current_section == 'timer':
        timer_section()
    elif st.session_state.current_section == 'motivation':
        motivation_section()
    
    st.markdown('</div></div>', unsafe_allow_html=True)

if __name__ == "__main__":
    main()
