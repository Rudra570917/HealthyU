# HealthyU - Fitness Tracking Web Application

A comprehensive Django-based fitness tracking platform that helps users create personalized workout plans, track their progress, and maintain healthy habits through smart exercise selection and progress monitoring. 

## 🌟 Features

### 1. User Authentication & Profiles
- Secure signup and login system
- User profiles with activity tracking
- Profile icons with user initials
- Personalized dashboard

### 2. Two Types of Exercise Plans

#### Manual Plan (Create Yourself)
- User manually selects exercises from the create plan page
- Full control: create, view, delete, and track progress
- Daily session tracking with detailed reports
- Daily, weekly, and monthly progress charts
- Session reports with exercise completion status

#### Customized Plan
- Personalized through 4-step onboarding wizard
- Smart algorithm considers:
  - Fitness experience level (Beginner/Intermediate/Advanced)
  - Injuries (Shoulder/Leg/Back/Knee)
  - Fitness goals (Fat Loss/Muscle Gain/Maintenance)
  - BMI and body metrics
  - Weekly workout schedule
- 30+ exercises with goal-specific selection
- View-only (no progress tracking)
- Displayed directly in profile with weekly schedule

### 3. Smart Exercise Selection
- **Fat Loss Exercises**: Burpees, Jumping Jacks, High Knees, Mountain Climbers, Jump Squats
- **Muscle Gain Exercises**: Push Ups, Pull Ups, Squats, Lunges, Plank, Glute Bridges
- **Maintenance Exercises**: Wall Sit, Arm Circles, Leg Raises, Side Plank
- **Yoga Poses**: 10 poses from beginner to intermediate
- **Meditation**: 3 types for all levels

### 4. Progress Tracking (Manual Plans Only)
- Daily session tracking with exercise completion
- Progress percentage calculation
- Session reports with detailed breakdowns
- Visual progress charts (daily, weekly, monthly)
- One session per day limit

### 5. Challenges
- Daily exercise challenges
- Challenge completion tracking
- Step-by-step exercise guidance

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- Django 5.1.5
- SQLite (included with Python)

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/Rudra570917/HealthyU_Project.git
cd HealthyU/HealthyU
```

2. **Create and activate virtual environment**
```bash
python -m venv env
env\Scripts\activate  # Windows
# or
source env/bin/activate  # Mac/Linux
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Run migrations**
```bash
cd HealthyU
python manage.py migrate
```

5. **Create superuser (optional)**
```bash
python manage.py createsuperuser
```

6. **Run the development server**
```bash
python manage.py runserver
```

7. **Access the application**
```
http://127.0.0.1:8000/
```

## 📁 Project Structure

```
HealthyU/
├── HealthyU/              # Django project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── tracker/               # Main application
│   ├── models.py         # Database models
│   ├── views.py          # View functions
│   ├── urls.py           # URL routing
│   ├── utils.py          # Helper functions
│   ├── signals.py        # Django signals
│   ├── admin.py          # Admin configuration
│   ├── templates/        # HTML templates
│   │   └── tracker/
│   │       ├── auth/     # Login, signup
│   │       ├── home/     # Homepage
│   │       ├── profile/  # User profile
│   │       ├── plan/     # Exercise plans
│   │       ├── session/  # Workout sessions
│   │       ├── progress/ # Progress tracking
│   │       ├── challenges/ # Challenges
│   │       ├── onboarding/ # Fitness onboarding
│   │       └── partials/ # Reusable components
│   ├── static/           # CSS, JS, images
│   │   └── tracker/
│   │       ├── css/
│   │       └── js/
│   └── migrations/       # Database migrations
├── db.sqlite3            # SQLite database
├── manage.py             # Django management script
└── requirements.txt      # Python dependencies
```

## 💾 Database Models

### User-Related Models
- **User**: Django's built-in user model
- **UserProfile**: Activity tracking and session management
- **UserFitnessProfile**: Height, weight, age, BMI, experience, injuries, goals, schedule

### Plan Models
- **ExercisePlan**: User's exercise plan with plan_type (manual/customized)
  - Manual: User creates their own plan with full control - can create, view, delete, and track progress
  - Customized: Auto-generated from onboarding wizard, view-only (no tracking)
- **PlanItem**: Individual exercises in a plan

### Session Models
- **SessionRecord**: Daily workout session records
- **DailyProgress**: Daily progress percentage and points

### Challenge Models
- **ChallengeMaster**: Global challenges
- **UserChallengeLog**: User's challenge completion

## 🎯 User Flows

### New User Signup Flow
```
Signup → Plan Selection Page
         ↓                    ↓
   Create Yourself      Customized Plan
         ↓                    ↓
   Create Plan Page     4-Step Wizard
         ↓                    ↓
      Profile ← ← ← ← ← ← Profile
```

### Manual Plan Flow
```
Profile → Create Plan → Select Exercises → Save
         ↓
Profile → View Plan Button → view_plan.html
         ↓
Today's Session → Track Progress → Session Report
```

### Customized Plan Flow
```
Profile → Exercises Shown Below (View Only)
         ↓
No Progress Tracking Available
         ↓
Weekly Schedule & Rest Days Displayed
```

## 🔧 Key Features Explained

### Plan Type Comparison

| Feature | Manual Plan (Create Yourself) | Customized Plan |
|---------|-------------------------------|-----------------|
| Creation | User selects exercises | 4-step wizard |
| View Page | ✅ view_plan.html | ❌ Profile only |
| Tracking | ✅ Full tracking | ❌ No tracking |
| Progress | ✅ Yes | ❌ No |
| Delete | ✅ Yes | ❌ No |
| Exercise Count | User choice | 7-10 based on level |
| Weekly Schedule | ❌ No | ✅ Yes |
| Best For | Full control users | Personalized needs |

### Smart Exercise Algorithm

The customized plan uses a sophisticated algorithm that:

1. **Filters by Experience Level**
   - Beginner: 4 physical + 2 yoga + 1 meditation
   - Intermediate: 5 physical + 3 yoga + 1 meditation
   - Advanced: 6 physical + 3 yoga + 1 meditation

2. **Prioritizes Goal-Specific Exercises**
   - Fat Loss: High-intensity cardio (30% intensity boost)
   - Muscle Gain: Strength training (20% intensity boost)
   - Maintenance: Balanced exercises

3. **Excludes Injury-Prone Exercises**
   - Shoulder injury → No Push Ups, Pull Ups, Pike Push Ups
   - Leg injury → No Squats, Lunges, Jump Squats
   - Back injury → No Plank, Glute Bridges
   - Knee injury → No Lunges, Jump Squats

4. **Adjusts Intensity by BMI**
   - Underweight: 80% intensity
   - Normal: 100% intensity
   - Overweight: 90% intensity
   - Obese: 70% intensity

## 🎨 UI/UX Features

- Modern, responsive design for all devices
- Blue/purple gradient color scheme
- Smooth animations and transitions
- Card-based layouts
- Progress indicators
- Interactive forms with live validation
- BMI calculator with real-time updates
- Profile icons with user initials

## 🔐 Security Features

- Password validation (min 6 chars, uppercase, lowercase, number, special char)
- CSRF protection
- Login required decorators
- Server-side form validation
- SQL injection protection (Django ORM)

## 📊 Progress Tracking System

### For Manual Plans Only:
- **Daily Progress**: Track each day's workout completion
- **Weekly Progress**: Average progress over weeks
- **Monthly Progress**: Long-term trends
- **Session Reports**: Detailed breakdown of each workout
- **Activity Tracking**: Monitor workout consistency

### Skip Limit Rule:
- Maximum 25% of exercises can be skipped
- Progress calculated based on completed exercises
- One session per day limit enforced

## 🛠️ Admin Panel

Access at `/admin/` with superuser credentials:
- Manage users and profiles
- View all exercise plans
- Monitor session records
- Manage challenges
- View points transactions

## 📱 Responsive Design

- **Desktop**: Full-featured experience
- **Tablet**: Optimized layouts
- **Mobile**: Touch-friendly interface

## 🧪 Testing

### Test Scenarios:

1. **Manual Plan (Create Yourself)**
   - Create account → Choose "Create Yourself" → Create Plan → Select exercises → Save
   - View Plan → See all exercises
   - Start Today's Session → Complete exercises → View Report
   - Check Progress page for charts
   - Delete Plan option available

2. **Customized Plan - Fat Loss**
   - Signup → Choose Customized → Fill wizard (Intermediate, No injuries, Fat Loss)
   - See 5 fat-loss exercises (Burpees, High Knees, etc.)
   - Higher reps due to fat loss goal
   - View weekly schedule and rest days
   - No "Start Session" button (view only)

3. **Customized Plan - Muscle Gain + Injury**
   - Signup → Choose Customized → Fill wizard (Advanced, Shoulder injury, Muscle Gain)
   - See 6 muscle-gain exercises
   - NO shoulder exercises (Push Ups, Pull Ups excluded)
   - View weekly schedule and rest days
   - No "Start Session" button (view only)

##  Known Issues

None currently. Report issues to the development team.

## 🔄 Future Enhancements

- [ ] Workout videos and tutorials
- [ ] Nutrition tracking
- [ ] Mobile app (React Native)
- [ ] AI-powered exercise recommendations
- [ ] Integration with fitness wearables
- [ ] Custom challenge creation
- [ ] Export progress reports (PDF)
- [ ] Edit existing plans
- [ ] Exercise history and analytics

## 📝 License

This project is for educational purposes.

## 👥 Contributors

- Rudra Bhavsar
- Aryan Saini
- Hetvi Tank

## 📞 Support

For support, please contact the development team or create an issue in the repository.

##  Acknowledgments

- Django framework
- Bootstrap for UI components



---


**Last Updated**: February 2026  
## Made with ❤️ by HealthyU Team 
