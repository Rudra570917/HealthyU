<div align="center">
  
# 🏋️‍♂️ HealthyU - Fitness Tracking Web Application

[![Django](https://img.shields.io/badge/Django-5.1.5-092E20?style=for-the-badge&logo=django&logoColor=white)](https://www.djangoproject.com/)
[![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)](https://www.sqlite.org/)

**HealthyU** is a comprehensive Django-based fitness tracking platform designed to help users create personalized workout plans, track their daily progress, and maintain healthy habits through intelligent exercise recommendations.

[Features](#-features) • [Installation](#-getting-started) • [User Flows](#-user-flows) • [Contributors](#-contributors)

</div>

---

## 🌟 Key Features

### 1. Two Types of Exercise Plans
We understand that everyone's fitness journey is different. HealthyU offers two distinct paths:

#### 🛠️ Manual Plans (Create Yourself)
- **Total Control**: Manually select and build your own workout plans from our library of 30+ exercises.
- **Deep Tracking**: Log your daily sessions and view detailed session reports indicating which exercises you completed or skipped.
- **Visual Analytics**: Track your consistency through daily, weekly, and monthly progress charts.
- **Limit Rules**: Enforces a strict limit of one tracked session per day, requiring users to complete at least 75% of their exercises to log a successful session.

#### 🤖 Smart Customized Plans
- **Algorithm-Driven**: A 4-step wizard builds a tailored plan considering your:
  - Fitness Experience (Beginner, Intermediate, Advanced)
  - Pre-existing Injuries (Shoulder, Leg, Back, Knee)
  - Primary Goals (Fat Loss, Muscle Gain, Maintenance)
  - BMI & Body Metrics
- **Injury Prevention**: The algorithm dynamically filters out exercises that could aggravate specified injuries (e.g., removing Push-ups for shoulder injuries).
- **Goal Specific**: Adjusts workout intensity and provides a complete weekly schedule with designated rest days.

### 2. Gamification: Streaks & Points 🏆
- **Daily Streaks**: Completing a daily session or a challenge increases your active day streak.
- **Daily Challenges**: Users can choose to complete a daily physical challenge (e.g., a 20-minute run or 10,000 steps). Every completed challenge strictly awards **50 Reward Points**.
- **Validation**: Backend logic ensures users can only earn these challenge points once per calendar day to prevent abuse.

### 3. Diverse Exercise Library 📚
- **Fat Loss**: Burpees, Jumping Jacks, High Knees, Mountain Climbers.
- **Muscle Gain**: Push-ups, Pull-ups, Squats, Lunges, Plank.
- **Mind & Body**: 10 Yoga poses and 3 distinct Meditation routines for mental clarity.

### 4. UI/UX & Security 🔐
- **Modern UI**: Built with a sleek blue/purple gradient color scheme, interactive card layouts, and fully responsive CSS to look great on desktop, tablet, and mobile.
- **Security**: Strict password validation, CSRF protection, and SQL injection protection via the Django ORM.
- **Custom Pages**: Includes a properly integrated custom 404 Error page to keep users safely inside the application when they get lost.

---

## 🚀 Getting Started

Follow these instructions to get a copy of HealthyU up and running on your local machine.

### Prerequisites
- **Python** 3.8 or higher
- **Django** 5.1.5

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/Rudra570917/HealthyU.git
   cd HealthyU/HealthyU
   ```

2. **Create and activate a virtual environment**
   ```bash
   # On Windows
   python -m venv env
   env\Scripts\activate
   
   # On macOS/Linux
   python3 -m venv env
   source env/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run Database Migrations & Seed Challenges**
   ```bash
   python manage.py migrate
   
   # Load the 50-point global challenges into the database
   python manage.py shell -c "import seed_challenges; seed_challenges.run()"
   ```

5. **Start the Development Server**
   ```bash
   python manage.py runserver
   ```
   *Navigate to `http://127.0.0.1:8000/` in your browser!*

---

## 🎯 User Flows

### New User Signup Flow
```text
Signup → Plan Selection Page
         ↓                    ↓
   Create Yourself      Customized Plan
         ↓                    ↓
   Create Plan Page     4-Step Wizard
         ↓                    ↓
      Profile ← ← ← ← ← ← Profile
```

### Manual Plan Flow
```text
Profile → Create Plan → Select Exercises → Save
         ↓
Profile → View Plan Button → view_plan.html
         ↓
Today's Session → Track Progress → Session Report
```

---

## 📁 Database Models

HealthyU leverages a relational database structure powered by Django:

| Category | Models | Description |
| :--- | :--- | :--- |
| **Users** | `User`, `UserProfile`, `UserFitnessProfile` | Handles authentication, streaks, points, physical metrics, and onboarding data. |
| **Plans** | `ExercisePlan`, `PlanItem` | Links a user to their curated (manual) or generated (customized) exercise routines. |
| **Tracking** | `SessionRecord`, `DailyProgress` | Stores granular data on daily performance, skipped exercises, and calculated progress percentages. |
| **Rewards** | `ChallengeMaster`, `UserChallengeLog` | Stores global challenges and logs daily completions. |

---

## 👥 Contributors

Proudly developed by the **HealthyU Team**:
- **Rudra Bhavsar**
- **Aryan Saini**
- **Hetvi Tank**

<div align="center">
  <br>
  <i>Made with ❤️ by the HealthyU Team.</i>
</div>
