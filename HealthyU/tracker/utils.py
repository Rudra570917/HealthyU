from datetime import date

def update_streak_and_points(profile):
    today = date.today()

    if profile.last_activity == today:
        # already counted today
        return

    if profile.last_activity is None:
        profile.streak = 1
    else:
        delta = (today - profile.last_activity).days

        if delta == 1:
            profile.streak += 1
        else:
            profile.streak = 1

    profile.points += 10
    profile.last_activity = today
    profile.save()


def generate_personalized_plan(fitness_profile):
    """
    Generate a personalized exercise plan based on user's fitness profile.
    Returns a dict with exercises categorized by type.
    """
    from .models import ExercisePlan, PlanItem
    
    experience = fitness_profile.experience
    injuries = fitness_profile.get_injuries_list()
    bmi_category = fitness_profile.get_bmi_category()
    goal = fitness_profile.fitness_goal
    
    # Enhanced Exercise database with better categorization
    EXERCISE_DATABASE = {
        # ============ PHYSICAL EXERCISES - FAT LOSS FOCUSED ============
        "Burpees": {
            "level": "advanced", 
            "targets": ["leg", "shoulder"], 
            "category": "Physical Exercise", 
            "base_reps": 15, 
            "goal_focus": "fat_loss",
            "description": "A full-body exercise combining a squat, plank, push-up, and jump. Start standing, drop into a squat, kick feet back into plank, do a push-up, jump feet forward, and explosively jump up."
        },
        "Jumping Jacks": {
            "level": "beginner", 
            "targets": [], 
            "category": "Physical Exercise", 
            "base_reps": 20, 
            "goal_focus": "fat_loss",
            "description": "Stand with feet together and arms at sides. Jump while spreading legs shoulder-width apart and raising arms overhead. Jump back to starting position. Great cardio warm-up."
        },
        "High Knees": {
            "level": "beginner", 
            "targets": ["leg"], 
            "category": "Physical Exercise", 
            "base_reps": 30, 
            "goal_focus": "fat_loss",
            "description": "Run in place while lifting knees as high as possible, ideally to hip level. Pump arms naturally. Excellent for cardiovascular endurance and leg strength."
        },
        "Mountain Climbers": {
            "level": "intermediate", 
            "targets": ["leg"], 
            "category": "Physical Exercise", 
            "base_reps": 20, 
            "goal_focus": "fat_loss",
            "description": "Start in plank position. Alternate bringing knees toward chest in a running motion while keeping core engaged. Maintains plank position throughout for core stability."
        },
        "Jump Squats": {
            "level": "advanced", 
            "targets": ["leg", "knee"], 
            "category": "Physical Exercise", 
            "base_reps": 15, 
            "goal_focus": "fat_loss",
            "description": "Perform a regular squat, then explosively jump up. Land softly and immediately lower into next squat. Builds explosive power and burns calories effectively."
        },
        "Jump Rope": {
            "level": "intermediate", 
            "targets": [], 
            "category": "Physical Exercise", 
            "base_reps": 100, 
            "goal_focus": "fat_loss",
            "description": "Jump over a rope swung under feet and over head. Keep jumps low and land on balls of feet. Excellent cardio exercise that improves coordination and endurance."
        },
        
        # ============ PHYSICAL EXERCISES - MUSCLE GAIN FOCUSED ============
        "Push Ups": {
            "level": "beginner", 
            "targets": ["shoulder", "chest"], 
            "category": "Physical Exercise", 
            "base_reps": 12, 
            "goal_focus": "muscle_gain",
            "description": "Start in plank position with hands shoulder-width apart. Lower body until chest nearly touches floor, then push back up. Keep body straight throughout. Builds chest, shoulders, and triceps."
        },
        "Pull Ups": {
            "level": "advanced", 
            "targets": ["shoulder", "back"], 
            "category": "Physical Exercise", 
            "base_reps": 8, 
            "goal_focus": "muscle_gain",
            "description": "Hang from bar with palms facing away. Pull body up until chin clears bar, then lower with control. Excellent for back, biceps, and grip strength."
        },
        "Squats": {
            "level": "intermediate", 
            "targets": ["leg"], 
            "category": "Physical Exercise", 
            "base_reps": 15, 
            "goal_focus": "muscle_gain",
            "description": "Stand with feet shoulder-width apart. Lower hips back and down as if sitting in a chair, keeping chest up and knees behind toes. Push through heels to stand. Builds leg and glute strength."
        },
        "Lunges": {
            "level": "intermediate", 
            "targets": ["leg", "knee"], 
            "category": "Physical Exercise", 
            "base_reps": 12, 
            "goal_focus": "muscle_gain",
            "description": "Step forward with one leg, lowering hips until both knees are bent at 90 degrees. Push back to starting position. Alternate legs. Strengthens quads, hamstrings, and glutes."
        },
        "Plank": {
            "level": "intermediate", 
            "targets": ["back"], 
            "category": "Physical Exercise", 
            "base_reps": 45, 
            "goal_focus": "muscle_gain",
            "description": "Hold body in straight line from head to heels, supported on forearms and toes. Keep core tight and hips level. Builds core strength and stability."
        },
        "Glute Bridges": {
            "level": "intermediate", 
            "targets": ["back", "leg"], 
            "category": "Physical Exercise", 
            "base_reps": 15, 
            "goal_focus": "muscle_gain",
            "description": "Lie on back with knees bent and feet flat. Lift hips toward ceiling, squeezing glutes at top. Lower with control. Strengthens glutes, hamstrings, and lower back."
        },
        "Diamond Push Ups": {
            "level": "advanced", 
            "targets": ["shoulder", "chest"], 
            "category": "Physical Exercise", 
            "base_reps": 10, 
            "goal_focus": "muscle_gain",
            "description": "Push-up with hands close together forming a diamond shape with thumbs and index fingers. Emphasizes triceps more than regular push-ups. Advanced chest and arm builder."
        },
        "Pike Push Ups": {
            "level": "advanced", 
            "targets": ["shoulder"], 
            "category": "Physical Exercise", 
            "base_reps": 10, 
            "goal_focus": "muscle_gain",
            "description": "Start in downward dog position with hips high. Bend elbows to lower head toward floor, then push back up. Targets shoulders and prepares for handstand push-ups."
        },
        
        # ============ PHYSICAL EXERCISES - MAINTENANCE ============
        "Wall Sit": {
            "level": "beginner", 
            "targets": ["leg"], 
            "category": "Physical Exercise", 
            "base_reps": 30, 
            "goal_focus": "maintenance",
            "description": "Lean against wall with feet shoulder-width apart. Slide down until thighs are parallel to floor, as if sitting in invisible chair. Hold position. Builds leg endurance."
        },
        "Arm Circles": {
            "level": "beginner", 
            "targets": ["shoulder"], 
            "category": "Physical Exercise", 
            "base_reps": 15, 
            "goal_focus": "maintenance",
            "description": "Extend arms straight out to sides at shoulder height. Make small circles, gradually increasing size. Reverse direction. Warms up shoulders and improves mobility."
        },
        "Leg Raises": {
            "level": "intermediate", 
            "targets": ["back"], 
            "category": "Physical Exercise", 
            "base_reps": 12, 
            "goal_focus": "maintenance",
            "description": "Lie on back with legs straight. Keeping legs together and straight, lift them to 90 degrees, then lower with control. Strengthens lower abs and hip flexors."
        },
        "Side Plank": {
            "level": "intermediate", 
            "targets": ["back"], 
            "category": "Physical Exercise", 
            "base_reps": 30, 
            "goal_focus": "maintenance",
            "description": "Lie on side, prop up on forearm with elbow under shoulder. Lift hips to form straight line from head to feet. Hold position. Builds oblique and core strength."
        },
        
        # ============ YOGA - ALL GOALS ============
        "Mountain Pose": {
            "level": "beginner", 
            "targets": [], 
            "category": "Yoga", 
            "base_reps": 5, 
            "goal_focus": "all",
            "description": "Stand tall with feet together, arms at sides. Distribute weight evenly, engage thighs, lift chest. Foundation pose that improves posture and body awareness."
        },
        "Tree Pose": {
            "level": "beginner", 
            "targets": ["leg"], 
            "category": "Yoga", 
            "base_reps": 5, 
            "goal_focus": "all",
            "description": "Stand on one leg, place other foot on inner thigh or calf (not knee). Bring hands to prayer position or overhead. Improves balance and focus."
        },
        "Child's Pose": {
            "level": "beginner", 
            "targets": [], 
            "category": "Yoga", 
            "base_reps": 3, 
            "goal_focus": "all",
            "description": "Kneel and sit back on heels, then fold forward with arms extended. Rest forehead on floor. Gentle resting pose that stretches back and hips."
        },
        "Cat–Cow Pose": {
            "level": "beginner", 
            "targets": ["back"], 
            "category": "Yoga", 
            "base_reps": 10, 
            "goal_focus": "all",
            "description": "On hands and knees, alternate between arching back (cow) and rounding spine (cat). Synchronize with breath. Increases spine flexibility and relieves back tension."
        },
        "Downward Dog": {
            "level": "beginner", 
            "targets": ["shoulder"], 
            "category": "Yoga", 
            "base_reps": 5, 
            "goal_focus": "all",
            "description": "From hands and knees, lift hips up and back forming inverted V-shape. Press heels toward floor, straighten legs. Stretches hamstrings, calves, and shoulders."
        },
        "Warrior II": {
            "level": "intermediate", 
            "targets": ["leg"], 
            "category": "Yoga", 
            "base_reps": 5, 
            "goal_focus": "all",
            "description": "Stand with legs wide, turn one foot out. Bend front knee to 90 degrees, extend arms parallel to floor. Gaze over front hand. Builds leg strength and stamina."
        },
        "Triangle Pose": {
            "level": "intermediate", 
            "targets": ["back"], 
            "category": "Yoga", 
            "base_reps": 5, 
            "goal_focus": "all",
            "description": "Stand with legs wide, reach toward front foot while keeping legs straight. Place hand on shin or floor, extend other arm up. Stretches sides and improves balance."
        },
        "Cobra Pose": {
            "level": "intermediate", 
            "targets": ["back"], 
            "category": "Yoga", 
            "base_reps": 5, 
            "goal_focus": "all",
            "description": "Lie face down, place hands under shoulders. Press up, lifting chest while keeping hips on floor. Strengthens spine and opens chest and shoulders."
        },
        "Chair Pose": {
            "level": "intermediate", 
            "targets": ["leg"], 
            "category": "Yoga", 
            "base_reps": 5, 
            "goal_focus": "all",
            "description": "Stand with feet together, bend knees and lower hips as if sitting in chair. Raise arms overhead. Strengthens legs, ankles, and core."
        },
        "Bridge Pose": {
            "level": "intermediate", 
            "targets": ["back", "leg"], 
            "category": "Yoga", 
            "base_reps": 5, 
            "goal_focus": "all",
            "description": "Lie on back with knees bent. Lift hips high, interlace fingers under back. Opens chest and hip flexors while strengthening back and glutes."
        },
        
        # ============ MEDITATION - ALL GOALS ============
        "Mindfulness Meditation": {
            "level": "beginner", 
            "targets": [], 
            "category": "Meditation", 
            "base_reps": 10, 
            "goal_focus": "all",
            "description": "Sit comfortably with eyes closed. Focus on present moment, observing thoughts without judgment. When mind wanders, gently return focus to breath. Reduces stress and improves mental clarity."
        },
        "Breathing Meditation": {
            "level": "beginner", 
            "targets": [], 
            "category": "Meditation", 
            "base_reps": 10, 
            "goal_focus": "all",
            "description": "Sit in comfortable position. Focus entirely on natural breath - inhale and exhale. Count breaths or observe sensation of air. Calms nervous system and improves focus."
        },
        "Gratitude Meditation": {
            "level": "beginner", 
            "targets": [], 
            "category": "Meditation", 
            "base_reps": 10, 
            "goal_focus": "all",
            "description": "Sit quietly and reflect on things you're grateful for. Visualize people, experiences, or aspects of life that bring joy. Enhances positive emotions and well-being."
        },
    }
    
    # Filter exercises based on experience level
    if experience == "beginner":
        allowed_levels = ["beginner"]
        physical_count = 4
        yoga_count = 2
    elif experience == "intermediate":
        allowed_levels = ["beginner", "intermediate"]
        physical_count = 5
        yoga_count = 3
    else:  # advanced
        allowed_levels = ["beginner", "intermediate", "advanced"]
        physical_count = 6
        yoga_count = 3
    
    # Filter out exercises that target injured areas
    def is_safe_exercise(exercise_name, exercise_data):
        if not injuries:
            return True
        targets = exercise_data.get("targets", [])
        for injury in injuries:
            if injury.lower() in targets:
                return False
        return True
    
    # Filter by goal focus
    def matches_goal(exercise_data):
        goal_focus = exercise_data.get("goal_focus", "all")
        if goal_focus == "all":
            return True
        return goal_focus == goal
    
    # Select exercises
    selected_exercises = []
    
    # Physical exercises - prioritize goal-specific ones
    physical_pool = [
        (name, data) for name, data in EXERCISE_DATABASE.items()
        if data["category"] == "Physical Exercise"
        and data["level"] in allowed_levels
        and is_safe_exercise(name, data)
        and matches_goal(data)
    ]
    
    # If not enough goal-specific exercises, add maintenance ones
    if len(physical_pool) < physical_count:
        maintenance_pool = [
            (name, data) for name, data in EXERCISE_DATABASE.items()
            if data["category"] == "Physical Exercise"
            and data["level"] in allowed_levels
            and is_safe_exercise(name, data)
            and data.get("goal_focus") == "maintenance"
        ]
        physical_pool.extend(maintenance_pool)
    
    import random
    random.shuffle(physical_pool)
    selected_exercises.extend(physical_pool[:physical_count])
    
    # Yoga exercises
    yoga_pool = [
        (name, data) for name, data in EXERCISE_DATABASE.items()
        if data["category"] == "Yoga"
        and data["level"] in allowed_levels
        and is_safe_exercise(name, data)
    ]
    random.shuffle(yoga_pool)
    selected_exercises.extend(yoga_pool[:yoga_count])
    
    # Meditation (always add one)
    meditation_pool = [
        (name, data) for name, data in EXERCISE_DATABASE.items()
        if data["category"] == "Meditation"
    ]
    random.shuffle(meditation_pool)
    selected_exercises.extend(meditation_pool[:1])
    
    # Adjust intensity based on BMI and goal
    def adjust_reps(base_reps, category, goal_focus):
        multiplier = 1.0
        
        # BMI adjustment
        if bmi_category == "Underweight":
            multiplier *= 0.8
        elif bmi_category == "Overweight":
            multiplier *= 0.9
        elif bmi_category == "Obese":
            multiplier *= 0.7
        
        # Goal adjustment
        if goal == "fat_loss":
            if goal_focus == "fat_loss":
                multiplier *= 1.3  # Extra boost for fat loss exercises
            else:
                multiplier *= 1.1
        elif goal == "muscle_gain":
            if goal_focus == "muscle_gain":
                multiplier *= 1.2  # Extra boost for muscle gain exercises
            else:
                multiplier *= 1.0
        
        # Category adjustment
        if category == "Meditation":
            return int(base_reps * multiplier)  # minutes
        else:
            return max(5, int(base_reps * multiplier))  # reps/freq
    
    # Create the plan
    plan_data = []
    for name, data in selected_exercises:
        adjusted_value = adjust_reps(data["base_reps"], data["category"], data.get("goal_focus", "all"))
        unit = "min" if data["category"] == "Meditation" else "freq"
        
        plan_data.append({
            "name": name,
            "category": data["category"],
            "value": adjusted_value,
            "unit": unit,
            "description": data.get("description", "")
        })
    
    return plan_data
