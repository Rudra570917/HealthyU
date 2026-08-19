import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'HealthyU.settings')
django.setup()

from tracker.models import ChallengeMaster

challenges_data = [
    {
        "day_number": 1,
        "title": "Morning Runner",
        "description": "Start your day with a burst of energy! Complete a 20-minute run or jog.",
        "value": 20,
        "unit": "min",
        "reward_points": 50,
        "steps": ["Put on running shoes", "Warm up for 2 minutes", "Run or jog for 20 minutes", "Cool down and stretch"]
    },
    {
        "day_number": 2,
        "title": "Push-up Master",
        "description": "Build upper body strength. Do 50 push-ups (can be broken into sets).",
        "value": 50,
        "unit": "freq",
        "reward_points": 50,
        "steps": ["Find a comfortable space", "Do sets of 10-15 push-ups", "Rest 30 seconds between sets", "Complete 50 total"]
    },
    {
        "day_number": 3,
        "title": "Zen Master",
        "description": "Focus your mind and find your inner peace. Complete 15 minutes of meditation.",
        "value": 15,
        "unit": "min",
        "reward_points": 50,
        "steps": ["Find a quiet room", "Sit comfortably", "Close your eyes and focus on your breath for 15 minutes"]
    },
    {
        "day_number": 4,
        "title": "Core Crusher",
        "description": "Strengthen your core. Complete a 5-minute plank challenge (total time, can be broken up).",
        "value": 5,
        "unit": "min",
        "reward_points": 50,
        "steps": ["Get into plank position", "Hold for as long as possible", "Rest briefly, then repeat until 5 minutes total is reached"]
    },
    {
        "day_number": 5,
        "title": "Water Warrior",
        "description": "Stay hydrated! Drink 8 glasses of water today.",
        "value": 8,
        "unit": "freq",
        "reward_points": 50,
        "steps": ["Drink a glass when you wake up", "Keep a water bottle with you", "Log each glass until you hit 8"]
    },
    {
        "day_number": 6,
        "title": "Step Master",
        "description": "Get moving! Walk 10,000 steps today.",
        "value": 10000,
        "unit": "freq",
        "reward_points": 50,
        "steps": ["Take a morning walk", "Walk during your lunch break", "Take the stairs instead of the elevator"]
    },
    {
        "day_number": 7,
        "title": "Leg Day Legend",
        "description": "Build lower body strength. Complete 100 squats throughout the day.",
        "value": 100,
        "unit": "freq",
        "reward_points": 50,
        "steps": ["Do 25 squats in the morning", "Do 25 before lunch", "Do 25 in the afternoon", "Do 25 in the evening"]
    },
    {
        "day_number": 8,
        "title": "Flexibility Focus",
        "description": "Improve your mobility. Do 20 minutes of deep stretching or yoga.",
        "value": 20,
        "unit": "min",
        "reward_points": 50,
        "steps": ["Find a yoga mat", "Perform full-body stretches", "Hold each stretch for 30 seconds"]
    },
    {
        "day_number": 9,
        "title": "Mind & Body",
        "description": "Combine physical and mental wellness. Do both 10m yoga and 10m meditation today.",
        "value": 20,
        "unit": "min",
        "reward_points": 50,
        "steps": ["Do 10 minutes of yoga", "Follow immediately with 10 minutes of meditation"]
    },
    {
        "day_number": 10,
        "title": "HIIT Hero",
        "description": "Push your cardiovascular limits. Complete a 20-minute High Intensity Interval Training workout.",
        "value": 20,
        "unit": "min",
        "reward_points": 50,
        "steps": ["Warm up for 3 minutes", "40 seconds intense exercise, 20 seconds rest (repeat for 15 mins)", "Cool down for 2 minutes"]
    }
]

def run():
    print("Seeding ChallengeMaster data (Updating points to 50)...")
    count = 0
    for data in challenges_data:
        obj, created = ChallengeMaster.objects.update_or_create(
            day_number=data['day_number'],
            defaults={
                'title': data['title'],
                'description': data['description'],
                'value': data['value'],
                'unit': data['unit'],
                'reward_points': data['reward_points'],
                'steps': data['steps'],
            }
        )
        if created:
            count += 1
            print(f"Created Challenge: Day {data['day_number']} - {data['title']}")
        else:
            print(f"Updated Challenge: Day {data['day_number']} - {data['title']}")
            
    print(f"Successfully seeded {len(challenges_data)} challenges ({count} newly created).")

if __name__ == "__main__":
    run()
